# Amazon E-commerce Sales Analytics Dashboard

Welcome to the **Amazon E-commerce Sales Analytics** project! This repository contains a comprehensive data analysis pipeline designed to transform raw sales data into actionable business intelligence. From messy spreadsheets to a polished Power BI dashboard, this project demonstrates the full lifecycle of a data analytics workflow.

## Project Overview

In the fast-paced world of e-commerce, data is the compass that guides strategic decisions. This project focuses on analyzing Amazon sales reports to uncover trends in revenue, customer behavior, and operational efficiency. By leveraging Python for data engineering and Power BI for visualization, we've built a tool that helps stakeholders understand what's selling, where it's going, and how to optimize for the future.

## Tech Stack

The project utilizes a robust stack of modern data tools:

| Tool | Purpose |
| :--- | :--- |
| **Python** | Data cleaning, preprocessing, and exploratory analysis (Pandas, Matplotlib) |
| **SQL (PostgreSQL)** | Advanced querying and data management |
| **Power BI** | Interactive dashboarding and visual storytelling |
| **Windows 11** | Primary development and execution environment |

## Project Workflow

```text
Raw CSV Data
   ↓
Python Data Cleaning & Preprocessing
   ↓
PostgreSQL Database Integration
   ↓
SQL Querying & Analysis
   ↓
Power BI Dashboard Visualization
   ↓
Business Insights & Recommendations
```

## Project Structure

```text
Amazon-Ecommerce-Sales-Analytics/
│
├── data/
├── scripts/
│   ├── data_cleaning.py
│   ├── eda.py
│
├── sql/
│   ├── schema.sql
│   ├── queries.sql
│
├── dashboard/
│   ├── amazon_dashboard.pbix
│
├── screenshots/
│   ├── dashboard_page1.png
│   ├── dashboard_page2.png
│
├── requirements.txt
└── README.md
```

## Dataset

The analysis is based on the **Amazon Sale Report**, a detailed dataset containing over 100,000 transactions. It includes critical business fields such as:
- **Order Details**: Order ID, Date, Status, Quantity, and Amount.
- **Product Information**: Category, Size, Style, and SKU.
- **Logistics**: Fulfillment method (Amazon vs. Merchant), Ship City, and Ship State.

> **Note**: The raw data undergoes significant cleaning to remove cancellations, handle missing values, and normalize formats for accurate reporting.

## Features

- **Automated Data Cleaning**: A Python script that handles the "heavy lifting" of data preparation.
- **Trend Analysis**: Identification of peak sales months and seasonal patterns.
- **Geographic Insights**: Mapping revenue distribution across different states.
- **Inventory Optimization**: Analysis of sales by product size and category to guide stock management.
- **Fulfillment Audit**: Comparing the performance of different shipping methods.

## Dashboard Preview

The project includes an interactive Power BI dashboard that provides a high-level view of key metrics.
![ge.png)\[alt tex!t\](ima](screenshots/dashboard.png)

## Insights Preview

The project also includes business insight with recommended strategies.
![alt text](<screenshots/business insights and recommendations .png>)

## Business Insights

Based on the analysis, several key strategic takeaways were identified:
- **Regional Dominance**: A few key states contribute to a majority of the revenue, suggesting focused marketing opportunities.
- **Category Focus**: The 'Set' category significantly outperforms others, indicating a strong consumer preference.
- **Sizing Trends**: Demand is heavily concentrated in M, L, and XL sizes, which is crucial for inventory planning.
- **Logistics Efficiency**: Amazon fulfillment remains the preferred and most efficient method for the majority of orders.

## Key KPIs

- Total Revenue: ₹7.16 Cr+
- Total Orders: 103K+
- Average Order Value (AOV): ₹695+
- Amazon Fulfillment Share: 70.59%
- Top Category Contribution: 49.85%

## How to Run

Since you are using **Windows 11**, follow these steps to set up the project locally:

### 1. Clone the Project
Download the project files and navigate to the project root directory in your terminal (Command Prompt or PowerShell).

### 2. Set Up a Virtual Environment
It is recommended to use a virtual environment to keep your dependencies organized:
```powershell
# Create the environment
python -m venv venv

# Activate the environment
.\venv\Scripts\activate
```

### 3. Install Dependencies
Install the required Python libraries using the provided `requirements.txt`:
```powershell
pip install -r requirements.txt
```

### 4. Run the Data Pipeline
Execute the cleaning and analysis scripts:
```powershell
# Clean the raw data
python scripts/data_cleaning.py

# Run exploratory analysis
python scripts/eda.py
```

### 5. View the Dashboard
To explore the interactive visuals, open the `Amazon Sales Dashboard.pbix` file located in the `dashboard/` folder using **Power BI Desktop**.

---
*Built as an end-to-end Business Intelligence and Data Analytics portfolio project.*

## Future Improvements

- Sales forecasting using Machine Learning
- Customer segmentation analysis
- Real-time dashboard integration
- Recommendation system for inventory planning

## License

This project is intended for educational and portfolio purposes.
