📊 Task 1 – Sales Performance Reporting Workbook

📝 Project Overview

This project generates a reusable monthly Excel sales report using Python. It analyzes sales performance, product revenue, regional sales, and salesperson performance.

🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- OpenPyXL
- CSV
- Excel

📂 Project Structure

- "generate_data.py" – Generates sample sales data.
- "build_report.py" – Creates the Excel sales report.
- "run.py" – Runs the complete project.
- "requirements.txt" – Required Python libraries.
- "data/" – Stores raw sales data.
- "output/" – Stores generated Excel reports.

🚀 How to Run

Step 1: Open Terminal

Open the project in VS Code or GitHub Codespaces.

Step 2: Navigate to Project Folder

cd /workspaces/Mavrista-Internship-Data-Analytics/task1_final/task1_final

Step 3: Install Requirements

python3 -m pip install -r requirements.txt

Step 4: Generate Sample Data

python3 generate_data.py

Step 5: Build Excel Report

python3 build_report.py

Step 6: Run Complete Project

Alternatively, run everything using:

python3 run.py

📈 Report Features

- Sales Summary
- Region-wise Sales Analysis
- Monthly Sales Trends
- Product-wise Sales
- Top 10 Products
- Top 5 Salespeople
- Month-over-Month Comparison
- Cleaned Raw Data

📁 Output

Generated Excel report:

"output/sales_report.xlsx"

In GitHub Codespaces, download the Excel file from the output folder to view it.

📊 Metric Definitions

- Sales = Quantity × Unit Price
- Average Order Value = Mean Sales per Order
- MoM Change % = Monthly Sales Growth Percentage

👨‍💻 Project Status

Successfully developed and tested using Python.