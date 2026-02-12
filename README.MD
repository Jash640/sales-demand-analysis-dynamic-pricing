# 📊 Sales Demand Analysis & Dynamic Pricing Simulation

## 🔍 Project Overview

This project analyzes historical **sales data** to discover demand trends, revenue patterns, and meaningful business insights using Python.
It also includes a **dynamic pricing simulation model** that adjusts product prices based on demand surge levels to evaluate potential revenue improvement.

---

## 🎯 Objectives

* Clean and preprocess raw sales data
* Calculate revenue-related business metrics
* Analyze monthly demand and revenue trends
* Identify high-demand (surge) periods
* Categorize customer deal sizes
* Simulate a demand-based pricing strategy
* Compare **static pricing revenue vs dynamic pricing revenue**

---

## 📁 Project Structure

```
sales-demand-analysis-dynamic-pricing/
│
├── data/
│   └── sales_data.csv
│
├── notebooks/
│   └── sales_demand_pricing_analysis.ipynb
│
├── images/
│   ├── revenue_by_deal_size.png
│   ├── monthly_revenue_trend.png
│   └── demand_surge_levels.png
│
├── requirements.txt
└── README.md
```

---

## 🧠 Business Logic Implemented

### 📌 Revenue Calculation

Revenue is derived using:

```
Revenue = Quantity Ordered × Price Each
```

---

### 📌 Demand Index

A **Demand Index** is calculated to measure how strong a month’s demand is compared to average demand:

```
Demand Index = Monthly Quantity / Average Quantity
```

---

### 📌 Surge Level Classification

| Demand Level | Business Meaning     |
| ------------ | -------------------- |
| Normal       | Regular sales period |
| High         | Above-average demand |
| Surge        | Peak sales period    |

---

### 📌 Dynamic Pricing Strategy

| Demand Level | Price Adjustment |
| ------------ | ---------------- |
| Normal       | Base price       |
| High         | +10%             |
| Surge        | +25%             |

This simulates real-world pricing models used in industries like e-commerce, airlines, and ride-sharing services.

---

## 📊 Visualizations

### Revenue by Deal Size

![Revenue by Deal Size](images/revenue_by_deal_size.png)

### Monthly Revenue Trend

![Monthly Revenue Trend](images/monthly_revenue_trend.png)

### Demand Surge Levels

![Demand Surge Levels](images/demand_surge_levels.png)

---

## 📈 Key Insights

* Sales demand varies significantly across months
* Surge periods contribute higher revenue
* Larger deals generate a major share of total revenue
* Dynamic pricing improves total revenue compared to static pricing

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib

---

## ▶ How to Run the Project

1. Clone this repository
2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the Jupyter Notebook or Python script

---

## 🚀 Outcome

This project demonstrates how **data analysis, demand modeling, and pricing strategy** can be combined to support **business decision-making and revenue optimization**.

---

⭐ Feedback and suggestions are welcome!
