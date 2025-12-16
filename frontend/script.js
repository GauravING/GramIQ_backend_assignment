function addExpenseRow() {
    const table = document.getElementById("expenseTable");
    const row = table.insertRow();

    row.innerHTML = `
        <td><input type="text" name="expense_category[]" required></td>
        <td><input type="number" step="0.01" name="expense_amount[]" required></td>
        <td><input type="date" name="expense_date[]" required></td>
        <td><input type="text" name="expense_description[]"></td>
        <td><button type="button" onclick="removeRow(this)">Remove</button></td>
    `;
}

function addIncomeRow() {
    const table = document.getElementById("incomeTable");
    const row = table.insertRow();

    row.innerHTML = `
        <td><input type="text" name="income_category[]" required></td>
        <td><input type="number" step="0.01" name="income_amount[]" required></td>
        <td><input type="date" name="income_date[]" required></td>
        <td><input type="text" name="income_description[]"></td>
        <td><button type="button" onclick="removeRow(this)">Remove</button></td>
    `;
}

function removeRow(button) {
    const row = button.closest("tr");
    row.remove();
}
