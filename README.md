# Sales and Customer Analytics

## 1. Project Overview

This project uses Python, SQL and MySQL to analyse retail sales transactions and generate business insights about product performance, regional sales and customer purchasing behaviour.

The analysis retrieves sales data from a MySQL database, processes it using Python and pandas, performs data quality checks, and exports the results into CSV files for further analysis and reporting. An interactive Power BI dashboard is also developed to visualize key sales performance indicators.

## 2. Business Problem

A retail business needs to understand how its products, regions and customers contribute to overall sales revenue.

Without proper sales analysis, management may struggle to identify its best-performing products, strongest sales regions and most valuable customers.

## 3. Project Objectives

- Retrieve retail sales data from a MySQL database.
- Calculate total revenue, number of orders and units sold.
- Analyse revenue by product.
- Identify the regions generating the highest revenue.
- Analyse customer purchasing performance.
- Check the dataset for missing values, duplicate records and invalid quantities or prices.
- Export analysis results into CSV files for reporting and visualization.
- Develop an interactive Power BI dashboard to communicate business insights.

## 4. Dataset

The project uses a retail sales dataset containing transaction information retrieved from MySQL.

The analysis uses the following fields:

- Order ID
- Order Date
- Customer Name
- Region
- Product Name
- Unit Price
- Quantity
- Revenue

Revenue is calculated as:

`Revenue = Unit Price × Quantity`

The working dataset contains 10 retail orders.

## 5. Tools and Technologies

- **Python:** Main programming language.
- **MySQL:** Relational database used to store sales records.
- **SQL:** Used to retrieve and combine data from multiple tables.
- **Pandas:** Used for data manipulation and analysis.
- **SQLAlchemy:** Used for database connectivity.
- **MySQL Connector:** Used to connect Python to MySQL.
- **Power BI:** Used for business reporting and visualization.

## 6. Methodology

### Step 1: Database Connection

Connected Python to MySQL to retrieve the retail sales records.

### Step 2: Data Extraction

Used SQL INNER JOIN operations to combine the Orders, Customers and Products tables.

### Step 3: Revenue Calculation

Calculated transaction revenue using product unit price multiplied by quantity purchased.

### Step 4: Sales Analysis

Grouped and analysed sales data by:

- Product
- Region
- Customer

Calculated total revenue, quantity sold, number of orders and revenue contribution percentages where applicable.

### Step 5: Data Quality Checks

Checked for:

- Missing values
- Duplicate records
- Invalid quantities
- Invalid product prices

### Step 6: Export

Exported the main sales dataset and three analytical summaries into CSV files.

### Step 7: Dashboard Development

Developed an interactive Power BI dashboard to present sales performance using KPI cards, charts and Product and Region slicers.

## 7. Key Findings

The analysis produced the following results:

### Product Performance

| Product | Revenue |
|---|---:|
| Laptop | NGN 2,500,000 |
| Phone | NGN 1,500,000 |
| Tablet | NGN 900,000 |

Laptops generated the highest revenue.

### Regional Performance

| Region | Revenue |
|---|---:|
| Lagos | NGN 2,900,000 |
| Ibadan | NGN 1,050,000 |
| Kano | NGN 500,000 |
| Abuja | NGN 450,000 |

Lagos generated the highest sales revenue.

### Customer Performance

| Customer | Revenue |
|---|---:|
| Ada | NGN 1,800,000 |
| Grace | NGN 1,100,000 |
| Mary | NGN 1,050,000 |
| Peter | NGN 500,000 |
| John | NGN 450,000 |

Ada generated the highest customer revenue.

### Overall Performance

- Total revenue: **NGN 4,900,000**
- Total orders: **10**
- Total units sold: **16**
- Average order value: **NGN 490,000**

## 8. Business Recommendations

- Maintain sufficient stock of laptops because they generate the highest revenue.
- Investigate the factors contributing to Lagos's strong sales performance.
- Develop customer retention strategies for high-value customers.
- Use regular sales reporting to monitor product, regional and customer performance.

## 9. Project Limitations

- The analysis uses only 10 retail orders, which is too small to represent the performance of a large retail business.
- The findings describe the available dataset and may not reflect broader customer behaviour.
- The analysis does not establish why customers purchase particular products.
- More historical sales data would be required for reliable long-term business forecasting.

## 10. Project Structure

```text
sales-customer-analytics/
│
├── README.md
├── requirements.txt
├── database_connection.py
├── sales_analysis.py
├── Retail_Sales_Dashboard.pbix
├── retail_sales_dashboard.png
│
└── output/
    ├── retail_sales_data.csv
    ├── product_analysis.csv
    ├── region_analysis.csv
    └── customer_analysis.csv
```

## 11. Installation and Execution

### Prerequisites

- Python
- MySQL Server
- A configured MySQL database containing the required Customers, Products and Orders tables.

### Step 1: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Configure database credentials

Create a local `.env` file and configure your own MySQL connection details.

Do not upload database passwords or other credentials to GitHub.

### Step 3: Run the analysis

```bash
python sales_analysis.py
```

The script retrieves the data, performs the analysis and exports four CSV files into the output folder.

## 12. Deliverables

- Python sales analysis script.
- MySQL database connection script.
- Main retail sales dataset.
- Product performance analysis.
- Regional performance analysis.
- Customer performance analysis.
- Interactive Power BI dashboard (PBIX file).
- Power BI dashboard screenshot.

## 13. Conclusion

This project demonstrates how Python, SQL and MySQL can be combined to transform retail transaction data into useful business information.

The analysis helps management understand revenue distribution across products, regions and customers and supports more informed sales decisions.

## 14. Power BI Dashboard

The Power BI dashboard provides an interactive overview of retail sales performance.

### Key Performance Indicators (KPIs)

- Total Revenue: NGN 4,900,000
- Total Orders: 10
- Total Units Sold: 16
- Average Order Value: NGN 490,000

### Dashboard Analysis

- Revenue by Product
- Revenue by Region
- Revenue by Customer
- Revenue Trend Over Time
- Interactive Product and Region slicers

### Dashboard Preview

![Retail Sales Dashboard](retail_sales_dashboard.png)

### Power BI Report

The interactive Power BI report is available in this repository as `Retail_Sales_Dashboard.pbix`. Download the file and open it using Power BI Desktop to explore the dashboard.
