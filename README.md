# Farm Finance Report Generator

A web-based application for farmers to track their farm finances, manage expenses and income, and generate comprehensive PDF reports with visual analytics.

## 📋 Features

- **Farmer & Crop Details Management**: Record farmer name, crop name, season, acreage, and location
- **Expense Tracking**: Add multiple expense entries with categories, amounts, dates, and descriptions
- **Income Tracking**: Record various income sources with detailed information
- **Financial Analysis**: 
  - Total income and expense calculation
  - Profit/loss computation
  - Cost per acre analysis
- **Visual Analytics**: Bar chart comparing income vs expenses
- **Comprehensive PDF Reports**: Auto-generated reports with ledger, breakdowns, and charts
- **Dynamic PDF Naming**: Files saved as `crop_acres_season_year.pdf`

## 🛠️ Technologies & Libraries Used

### Backend
- **Flask (3.0.0)**: Web framework for handling routes and serving the application
- **ReportLab (4.0.8)**: PDF generation library for creating detailed financial reports
- **Matplotlib (3.8.0)**: Data visualization library for generating charts

### Frontend
- **HTML5**: Structure and forms
- **CSS3**: Styling and layout
- **JavaScript**: Dynamic form row management

## 📁 Project Structure

```
GramIQ_backend_assignment/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── requirements.txt       # Python dependencies
│   ├── assets/               # Static assets (logos)
│   │   └── gramiq_logo.png
│   └── output/               # Generated PDFs and charts
├── frontend/
│   ├── index.html            # Main HTML form
│   ├── script.js             # JavaScript for dynamic forms
│   └── styles.css            # CSS styling
└── README.md                 # This file
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Edge, Safari)

### Installation Steps

1. **Clone or download the repository**
   ```bash
   cd GramIQ_backend_assignment
   ```

2. **Navigate to the backend directory**
   ```bash
   cd backend
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify the folder structure**
   - Ensure `assets/gramiq_logo.png` exists
   - The `output/` folder will be created automatically

## 🏃 How to Run the Application

### Step 1: Start the Flask Server

From the `backend` directory, run:

```bash
python app.py
```

You should see output similar to:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 2: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```
or
```
http://127.0.0.1:5000
```

⚠️ **Important**: Do NOT open `index.html` directly in the browser. Always access the application through the Flask server.

### Step 3: Use the Application

1. Fill in the **Farmer & Crop Details**:
   - Farmer name
   - Crop name
   - Season (Kharif, Rabi, Zaid, Other)
   - Total acres
   - Optional: Sowing date, harvest date, location

2. Add **Expense Details**:
   - Click "Add Expense" to add rows
   - Fill in category, amount, date, and description
   - Use "Remove" button to delete unwanted rows

3. Add **Income Details**:
   - Click "Add Income" to add rows
   - Fill in category, amount, date, and description
   - Use "Remove" button to delete unwanted rows

4. Click **"Generate PDF Report"** button

5. The PDF will automatically download with the filename format:
   ```
   cropname_acres_season_year.pdf
   ```
   Example: `wheat_10.5_rabi_2025.pdf`

## 📄 PDF Report Contents

The generated PDF includes:

1. **Header Section**:
   - GramIQ logo
   - Report title with crop, season, and year
   - Generation timestamp
   - Farmer name

2. **Finance Summary**:
   - Total Income
   - Total Expense
   - Profit/Loss
   - Cost per Acre

3. **Visual Chart**:
   - Bar chart comparing Income vs Expense

4. **Detailed Breakdowns**:
   - Expense breakdown table
   - Income breakdown table
   - Complete ledger (chronologically sorted)

5. **Footer**:
   - "Proudly maintained accounting with GramIQ"

## 🔧 Configuration

### Port Configuration
The application runs on port 5000 by default. To change this, modify the last line in `app.py`:
```python
app.run(debug=True, port=YOUR_PORT_NUMBER)
```

### Output Directory
Generated PDFs and charts are saved in `backend/output/`. This directory is automatically created if it doesn't exist.

## 🐛 Troubleshooting

### Issue: "Module not found" error
**Solution**: Make sure you've installed all dependencies:
```bash
pip install -r requirements.txt
```

### Issue: "Template not found" error
**Solution**: Ensure you're running `app.py` from the `backend` directory and the `frontend` folder exists at the same level as `backend`.

### Issue: Form submission doesn't work
**Solution**: Always access the application via `http://localhost:5000`, not by opening `index.html` directly.

### Issue: Logo not appearing in PDF
**Solution**: Verify that `backend/assets/gramiq_logo.png` exists.

## 📝 Development Notes

- The application uses Flask in debug mode for development
- PDF files are uniquely named to prevent overwrites
- All dates in the ledger are automatically sorted chronologically
- Form validation ensures required fields are filled

## 🤝 Support

For issues or questions, please refer to the troubleshooting section above or check the code comments in `app.py`.

---

**Version**: 1.0  
**Last Updated**: December 2025
