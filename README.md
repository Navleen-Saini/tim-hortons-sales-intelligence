# Tim Hortons Sales Intelligence

## About the Project

I built this project to practise SQL and Power BI using a sales dataset based on a fictional Tim Hortons store.

I used Python to generate the data, PostgreSQL to store and query it, and Power BI to build an interactive dashboard.

The project covers a full year of sales activity and focuses on questions such as:

- Which products and categories generate the most revenue?
- When are sales busiest during the day?
- How does revenue change across weekdays and weekends?
- Which payment methods are used most often?
- How do sales change from month to month?

**Note:** All data in this project is synthetic and was generated for learning and portfolio purposes. It does not represent actual Tim Hortons sales, prices, or business records.


## Dataset

The dataset covers January to December 2026 and represents sales activity at one fictional store.

I generated the data using Python and Pandas. It contains five main tables:

| Table | Records | Description |
|---|---:|---|
| stores | 1 | Store information |
| products | 46 | Product names, categories, and prices |
| dates | 365 | Calendar information |
| orders | 50,000 | Order dates, times, payment methods, and statuses |
| order_details | 99,999 | Products and quantities in each order |

The dataset includes completed, cancelled, and refunded orders.

I also added synthetic demand patterns based on time of day, day of the week, seasonal periods, and holidays to make the analysis more interesting.

All sales patterns and values are simulated, not actual company data.


## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Generate and validate sales data |
| Pandas | Data manipulation and CSV handling |
| PostgreSQL | Store and manage relational data |
| SQL | Query data and calculate sales metrics |
| Power BI | Build interactive dashboards |
| Git and GitHub | Version control and project documentation |

## Project Workflow

The project follows this process:

1. **Data generation:** Created synthetic products, dates, orders, and order details using Python.
2. **Data validation:** Checked for missing values, duplicate records, invalid references, and incorrect prices.
3. **Database loading:** Imported the CSV files into PostgreSQL.
4. **SQL analysis:** Created business queries and views to analyse sales performance.
5. **Dashboard development:** Connected Power BI to PostgreSQL and built three interactive report pages.

## Power BI Dashboard

I built the dashboard in Power BI with three report pages:

1. **Executive Overview** – Shows total revenue, completed orders, average order value, daily revenue trends, and revenue by category.
2. **Product Performance** – Compares products by revenue and quantity sold.
3. **Time Analysis** – Shows sales patterns by hour, weekday, month, and day type.

The report includes date and category slicers to explore the data.

## Dashboard Preview

[View the Full Power BI Dashboard (PDF)](powerbi/tim_hortons_sales_dashboard.pdf)


## Key Metrics

The analysis produced the following results:

| Metric | Result |
|---|---:|
| Total Revenue | $736,331.70 |
| Completed Orders | 47,977 |
| Average Order Value | $15.35 |
| Total Quantity Sold | 191,870 |

These figures are based on the synthetic dataset and are included to demonstrate the SQL analysis and Power BI dashboard.


## Business Rules

- Only completed orders are included in revenue calculations.
- Cancelled and refunded orders are excluded.
- Average Order Value is calculated as total revenue divided by completed orders.
- Average daily revenue includes all 365 dates, including dates with no sales.
- A zero-dollar item is allowed in the dataset to represent free products, such as water.
- All demand patterns and sales figures are simulated.


## SQL Analysis

I used SQL to answer business questions about sales performance, including:

- What is the total revenue and average order value?
- Which product categories generate the most revenue?
- Which products sell the most by revenue and quantity?
- Which payment methods are used most often?
- During which hours are sales highest?
- Which days of the week generate the most revenue?
- How does revenue change from month to month?
- How does weekday revenue compare with weekend revenue?
- What is the average daily revenue across the year?

I also created SQL views to simplify reporting and connect the analysis to Power BI.

## Business Insights

### Revenue by Product Category

- Lunch Wrap generated the highest revenue at $146,139, contributing approximately 19.8% of total revenue.
- Breakfast Wrap ranked second with $114,781 in revenue.
- Lunch Wrap and Breakfast Wrap together accounted for approximately 35.4% of total revenue.
- Timbits generated the lowest category revenue at $8,159.20.

These findings are based on the synthetic dataset and demonstrate how SQL and Power BI can be used to identify revenue patterns across product categories.

### Top Products by Revenue

- Habinaro Chicken Wrap ranked first, generating $39,491.50 in revenue.
- Cilantro Chicken Wrap ranked second with $39,140 in revenue.
- Eight of the ten highest-revenue products were wraps.
- The eight wrap products in the top ten generated a combined $285,619, representing approximately 38.8% of total revenue.

This analysis identifies the individual products contributing most to revenue in the synthetic dataset.


## How to Run the Project

### Prerequisites

Install the following:

- Python 3.10 or later
- PostgreSQL
- Power BI Desktop (optional, to explore the dashboard)

### 1. Clone the repository

```bash
git clone https://github.com/Navleen-Saini/tim-hortons-sales-intelligence.git
cd tim-hortons-sales-intelligence
```

### 2. Set up the Python environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```powershell
venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
pip install -r requirements.txt
```

### 3. Configure database credentials

Create a copy of `.env.example` and rename it to `.env`.

Update the database credentials in `.env`:

```env
DB_HOST=localhost
DB_NAME=tim_hortons_sales
DB_USER=postgres
DB_PASSWORD=your_password_here
DB_PORT=5432
```

### 4. Create the PostgreSQL database

Create a database named `tim_hortons_sales`.

Run `sql/schema.sql` to create the tables.

### 5. Load the data

The generated CSV files are already included in `data/raw/`.

Insert one store record into the `stores` table with `store_id = 1` before loading orders.

Run the Python loading scripts from the project root in this order:

```bash
python scripts/load_dates.py
python scripts/load_products.py
python scripts/load_orders.py
python scripts/load_order_details.py
```

### 6. Create SQL views

Run `sql/views.sql` in PostgreSQL.

You can then run the queries in `sql/analysis.sql` to explore the sales data.

### 7. Open the Power BI dashboard

Open `powerbi/tim_hortons_sales_dashboard.pbix` using Power BI Desktop.

If prompted, connect to your PostgreSQL database using your local connection settings.

The dashboard PDF is also available in the `powerbi/` folder.
\ No newline at the end of file