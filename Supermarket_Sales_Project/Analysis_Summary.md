# Supermarket Sales Analysis

## Dataset
- Rows: 1,000
- Columns: 16
- Date range: 2026-01-01 to 2026-06-30
- Missing values: 0

## Key Performance Indicators
| KPI | Result |
|---|---:|
| Total Sales | 1,530,541.63 EGP |
| Gross Income | 263,873.29 EGP |
| Transactions | 1,000 |
| Average Customer Rating | 7.13 / 10 |
| Quantity Sold | 5,638 |
| Average Sales per Transaction | 1,530.54 EGP |
| Total Tax | 187,961.23 EGP |

## Recommended dashboard visuals
1. KPI cards: Total Sales, Gross Income, Transactions, Average Rating.
2. Line chart: monthly Total Sales.
3. Horizontal bar chart: Total Sales by Product Category.
4. Bar chart: Total Sales by Branch (Cairo, Alexandria, Giza).
5. Donut chart: Total Sales by Payment Method.
6. Donut chart: Total Sales by Gender.
7. Optional slicers/filters: Date, City/Branch, Product Category, Customer Type, Payment Method.

## Notes
- `Branch` and `City` contain the same three labels in this dataset (Cairo, Alexandria, Giza); use one of them in the dashboard to avoid duplicate visuals.
- `Invoice_ID` is unique for all 1,000 rows, so transaction count can be calculated with DISTINCTCOUNT.
- Currency is shown as EGP based on the column names.
