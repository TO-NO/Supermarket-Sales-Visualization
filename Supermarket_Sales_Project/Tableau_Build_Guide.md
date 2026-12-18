# Tableau Build Guide

1. Open Tableau Desktop or Tableau Public.
2. Connect > To a File > Text File, then select `Supermarket_Sales_Analysis.csv`.
3. Confirm `Date` is a Date field and sales/income/quantity/rating fields are numeric.
4. Create these calculated fields:
   - Total Sales: `SUM([Total_Sales_EGP])`
   - Gross Income: `SUM([Gross_Income_EGP])`
   - Total Transactions: `COUNTD([Invoice_ID])`
   - Average Customer Rating: `AVG([Customer_Rating])`
   - Quantity Sold: `SUM([Quantity])`
   - Average Sale per Transaction: `SUM([Total_Sales_EGP]) / COUNTD([Invoice_ID])`
5. Create worksheets:
   - Monthly Sales Trend: Columns = MONTH([Date]); Rows = SUM([Total_Sales_EGP]); Marks = Line.
   - Sales by Category: Rows = Product_Category; Columns = SUM([Total_Sales_EGP]); Marks = Bar; sort descending.
   - Sales by Branch: Columns = Branch; Rows = SUM([Total_Sales_EGP]); Marks = Bar.
   - Payment Mix: Payment_Method on Color; SUM(Total_Sales_EGP) on Angle; Marks = Pie.
   - Gender Mix: Gender on Color; SUM(Total_Sales_EGP) on Angle; Marks = Pie.
6. Build a Dashboard (recommended size: 1300 x 800).
7. Add four KPI sheets across the top, then the monthly trend and category chart, then branch and payment/gender charts.
8. Add filters for Date, Branch, Product_Category, Customer_Type, and Payment_Method. Apply each filter to all relevant worksheets.
9. Save as `Supermarket_Sales_Dashboard.twbx` (Packaged Workbook) so the CSV travels with the workbook.
