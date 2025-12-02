📊 Retail Sales & Customer Behavior Analysis

Complete end-to-end data analytics project using Python, Pandas, Plotly, RFM Segmentation, and WSL + VS Code.

This project analyzes retail transaction data, cleans and processes it, explores customer behavior patterns, and produces visually appealing and interactive insights for business strategy.

🚀 Project Structure
retail-sales-customer-behavior/
│
├── data/
│   ├── raw/
│   │   └── retail_sales_raw.csv
│   ├── processed/
│   │   ├── retail_clean.csv
│   │   └── customers_rfm.csv
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   └── 03_customer_rfm_analysis.ipynb
│
├── images/
│   ├── monthly_revenue_by_year.png
│   ├── top_countries_revenue.png
│   ├── monthly_sales_trend.png
│   ├── rfm_segments_distribution.png
│   └── (other automatically exported charts)
│
└── README.md

📥 1. Load & Explore Data

Notebook: 01_data_exploration.ipynb

Load raw CSV data

Check missing values

Generate descriptive statistics

Create first visual insights

Add time-based columns (Year, Month, Day, Weekday, Hour)

Generate revenue (Quantity × Price)

🔍 Key Explorations

Monthly revenue trends

Top countries by revenue

Seasonal patterns

Customer purchasing behavior

Interactive visualizations using Plotly

All major charts are exported automatically to /images.

🧹 2. Data Cleaning

Notebook: 02_data_cleaning.ipynb

Cleaning steps include:

✔ Remove duplicates
✔ Drop negative quantities
✔ Drop rows with null customer IDs
✔ Standardize date formats
✔ Create final cleaned dataset retail_clean.csv

The cleaned file is saved automatically in:

data/processed/retail_clean.csv

🧩 3. Customer RFM Segmentation

Notebook: 03_customer_rfm_analysis.ipynb

RFM = Recency • Frequency • Monetary

A powerful model used in marketing and CRM to classify customers based on:

Recency → How long since the last purchase

Frequency → How often the customer buys

Monetary → Total amount spent

Steps performed

✔ Compute RFM metrics per customer
✔ Assign R, F, M scores
✔ Create overall RFM score
✔ Segment customers (VIP, High Value, Regular, At Risk, etc.)
✔ Export final file:

data/processed/customers_rfm.csv


✔ Generate charts showing segment distribution.

📸 4. Automatic Chart Export

All visualizations made with Plotly are automatically exported as:

.png — static image

.html — fully interactive (can be opened in browser or embedded in Notion)

Saved inside:

images/


This makes the project ideal for portfolios, dashboards, or Notion documentation.

🛠️ Technologies Used

Python 3

Pandas

NumPy

Plotly (Interactive Charts)

Seaborn / Matplotlib

WSL 2 (Ubuntu)

VS Code + Jupyter Notebooks

📈 Main Insights Generated

Rising holiday-season revenue

UK contributes the majority of total sales

Strong seasonal pattern in November/December

VIP customers represent a small % but high monetary value

At-risk customers identified for potential re-engagement campaigns

▶️ How to Run the Project

Clone or download the repository

Open in VS Code

Activate your Python environment

Run each notebook sequentially:

01_data_exploration.ipynb  
02_data_cleaning.ipynb  
03_customer_rfm_analysis.ipynb


Visualizations will appear inside /images.

⭐ Final Deliverables

✔ Clean dataset
✔ RFM customer segmentation
✔ Multiple interactive charts
✔ High-quality PNG graphs for portfolio
✔ Well-structured analytics project
✔ This README for documentation

📬 Author

Lara Alves - Data Analyst Based in Brazil
Data Analytics Portfolio Project
Built using Python 🐍 + VS Code + Plotly ✨