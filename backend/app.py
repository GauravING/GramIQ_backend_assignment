from flask import Flask, request, send_file, render_template
import os
from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Table, TableStyle, Image, Spacer
)
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

import matplotlib.pyplot as plt

# ---------------- PATH SETUP ----------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BACKEND_DIR = os.path.dirname(__file__)

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "frontend"),
    static_folder=os.path.join(BASE_DIR, "frontend")
)

OUTPUT_DIR = os.path.join(BACKEND_DIR, "output")
ASSETS_DIR = os.path.join(BACKEND_DIR, "assets")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():

    farmer_name = request.form.get("farmer_name")
    crop_name = request.form.get("crop_name")
    season = request.form.get("season")
    total_acres = float(request.form.get("total_acres", 0))

    # -------- EXPENSES --------
    expense_categories = request.form.getlist("expense_category[]")
    expense_amounts = request.form.getlist("expense_amount[]")
    expense_dates = request.form.getlist("expense_date[]")
    expense_desc = request.form.getlist("expense_description[]")

    expenses = []
    for c, a, d, desc in zip(
        expense_categories, expense_amounts, expense_dates, expense_desc
    ):
        expenses.append({
            "category": c,
            "amount": float(a),
            "date": d,
            "description": desc
        })

    # -------- INCOMES --------
    income_categories = request.form.getlist("income_category[]")
    income_amounts = request.form.getlist("income_amount[]")
    income_dates = request.form.getlist("income_date[]")
    income_desc = request.form.getlist("income_description[]")

    incomes = []
    for c, a, d, desc in zip(
        income_categories, income_amounts, income_dates, income_desc
    ):
        incomes.append({
            "category": c,
            "amount": float(a),
            "date": d,
            "description": desc
        })

    # -------- CALCULATIONS --------
    total_expense = sum(e["amount"] for e in expenses)
    total_income = sum(i["amount"] for i in incomes)
    profit_or_loss = total_income - total_expense
    cost_per_acre = total_expense / total_acres if total_acres > 0 else 0

    # -------- LEDGER --------
    ledger = []
    for e in expenses:
        ledger.append({
            "date": e["date"],
            "particulars": e["category"],
            "type": "Expense",
            "description": e["description"],
            "amount": e["amount"]
        })

    for i in incomes:
        ledger.append({
            "date": i["date"],
            "particulars": i["category"],
            "type": "Income",
            "description": i["description"],
            "amount": i["amount"]
        })

    ledger.sort(
        key=lambda x: datetime.strptime(x["date"], "%Y-%m-%d")
    )

    # -------- CHART --------
    unique_id = datetime.now().strftime("%Y%m%d%H%M%S")
    chart_path = os.path.join(OUTPUT_DIR, f"chart_{unique_id}.png")

    plt.bar(["Income", "Expense"], [total_income, total_expense])
    plt.title("Income vs Expense")
    plt.savefig(chart_path)
    plt.close()

    # -------- PDF --------
    # Dynamic filename: crop_acres_season_year
    crop_clean = crop_name.replace(" ", "_").lower()
    pdf_filename = f"{crop_clean}_{total_acres}_{season.lower()}_{datetime.now().year}.pdf"
    pdf_path = os.path.join(OUTPUT_DIR, pdf_filename)
    report_title = f"{crop_name} | {season} | {datetime.now().year}"
    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M")

    def draw_header_footer(canvas, doc):
        canvas.drawImage(
            os.path.join(ASSETS_DIR, "image.png"),
            40, 800, width=80, height=40, mask='auto'
        )
        canvas.setFont("Helvetica-Bold", 12)
        canvas.drawString(140, 820, report_title)

        canvas.setFont("Helvetica", 9)
        canvas.drawString(140, 805, f"Generated on: {timestamp}")
        canvas.drawString(140, 790, f"Farmer: {farmer_name}")

        canvas.setFont("Helvetica-Oblique", 9)
        canvas.drawCentredString(
            300, 30,
            "Proudly maintained accounting with GramIQ"
        )

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        topMargin=100,
        bottomMargin=60
    )

    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("<b>Finance Summary</b>", styles["Heading2"]))
    elements.append(Spacer(1, 15))

    summary_table = Table([
        ["Total Income", total_income],
        ["Total Expense", total_expense],
        ["Profit / Loss", profit_or_loss],
        ["Cost per Acre", cost_per_acre]
    ])

    summary_table.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("ALIGN", (1,1), (-1,-1), "RIGHT")
    ]))

    elements.append(summary_table)
    elements.append(Spacer(1, 20))
    elements.append(Image(chart_path, width=320, height=200))

    def build_table(title, headers, rows):
        elements.append(Spacer(1, 20))
        elements.append(Paragraph(f"<b>{title}</b>", styles["Heading2"]))
        table = Table([headers] + rows)
        table.setStyle(TableStyle([
            ("GRID", (0,0), (-1,-1), 1, colors.black),
            ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
            ("LEFTPADDING", (0,0), (-1,-1), 6),
            ("RIGHTPADDING", (0,0), (-1,-1), 6),
        ]))
        elements.append(table)

    build_table(
        "Expense Breakdown",
        ["Category", "Amount", "Date", "Description"],
        [[e["category"], e["amount"], e["date"], e["description"]] for e in expenses]
    )

    build_table(
        "Income Breakdown",
        ["Category", "Amount", "Date", "Description"],
        [[i["category"], i["amount"], i["date"], i["description"]] for i in incomes]
    )

    build_table(
        "Ledger",
        ["Date", "Particulars", "Type", "Description", "Amount"],
        [[l["date"], l["particulars"], l["type"], l["description"], l["amount"]] for l in ledger]
    )

    doc.build(elements, onFirstPage=draw_header_footer, onLaterPages=draw_header_footer)

    return send_file(pdf_path, as_attachment=True)

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
