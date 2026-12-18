# Supermarket Sales Analysis — Power BI & GitHub Section Project

A data visualization and version control section project analyzing supermarket sales transactions across three Egyptian branches (**Cairo**, **Giza**, and **Alexandria**) from **January 1, 2026** to **June 30, 2026**.

## Project Overview
This project fulfills the section requirements:
1. **Data Visualization (Power BI):** Building an interactive dashboard using `Supermarket_Sales_Analysis.csv` with summary KPIs and category/branch breakdowns.
2. **Version Control (Git & GitHub):** Managing and pushing the project files to GitHub using Git commands inside **VS Code**.

## Dataset Summary (`Supermarket_Sales_Analysis.csv`)
* **Total Transactions:** 1,000 invoices
* **Date Range:** `2026-01-01` to `2026-06-30` (180 distinct dates)
* **Branches / Cities:** Cairo (409 transactions), Alexandria (317 transactions), Giza (274 transactions)
* **Product Categories:** Electronic Accessories, Fashion Accessories, Home and Lifestyle, Sports and Travel, Health and Beauty, Food and Beverages
* **Total Sales:** `1,530,541.63 EGP`
* **Total Gross Income:** `263,873.29 EGP`
* **Total Quantity Sold:** `5,638` units
* **Average Sale per Transaction:** `1,530.54 EGP`
* **Average Customer Rating:** `7.13` / 10

### Dataset Columns
* `Invoice_ID`, `Date`, `Branch`, `City`
* `Customer_Type`, `Gender`, `Payment_Method`, `Customer_Rating`
* `Product_Category`, `Product`, `Quantity`, `Unit_Price_EGP`
* `COGS_EGP`, `Tax_14pct_EGP`, `Total_Sales_EGP`, `Gross_Income_EGP`

## Repository Structure
* `Supermarket_Sales_Analysis.csv` — Raw sales dataset
* `Power_BI_Visualization.pbix` — Power BI report and data model (`Quick Summary` measures and visuals)
* `dashboard_preview.png` — Screenshot of the Power BI dashboard
* `README.md` — Project documentation

## Git Commands Used in VS Code
```bash
git init
git add .
git commit -m "Add supermarket sales dataset, Power BI report, and README"
git branch -M main
git remote add origin [https://github.com/](https://github.com/)<your-username>/<your-repo-name>.git
git push -u origin main
