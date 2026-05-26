# Retail Intelligence Hub

An end-to-end retail analytics and automation project inspired by a real-world business scenario involving retail optimization and product recommendation.

## Project Overview

This project centralizes multiple data sources into a retail intelligence platform that helps identify:

- Which products perform best by region
- Which products should be removed or promoted
- Product replacement recommendations
- Inventory optimization opportunities
- Regional customer trends
- Automation opportunities

The goal is to reduce manual analysis and provide actionable business insights through dashboards and automation.

---

## Architecture

Data Sources:

1. SQL Server Database
    - Sales
    - Products
    - Customers
    - Inventory
    - Stores

2. CSV Source
    - MarketIntelligence.csv >>> (Trend and external market indicators)

3. API Source
    - ProductTrendAPI (FastAPI) >>> (Returns product trend metrics as JSON)

---

## Technologies Used

- SQL Server
- Python
- FastAPI
- Power BI
- Jupyter Notebook
- DAX
- ETL concepts

---

## Features

### Product Recommendation Engine

Calculates:

Final Score based on:

- Search trend score
- Customer interest score
- Seasonal demand
- Competition pressure
- Social buzz score

Actions generated:

- Promote
- Keep
- Remove

Replacement suggestions generated automatically.

Example:

Laptop → Remove in Quebec → Replace with Novel

---

### Dashboard Pages

#### Executive Summary

- Revenue overview
- Store performance
- Customer demographics

#### Store performance

- Final product scores
- Product recommendations
- Inventory vs sales velocity
- Province analysis

#### Product Replacement Recommendations

Shows:

- Products to Promote/Keep
- Products to remove


---

## Running API

Navigate to:

```bash
cd api
```

Run:

```bash
python -m uvicorn product_trends:app --reload
```

API endpoint:

```bash
http://127.0.0.1:8000/trends
```

---

## Screenshots

(Executive Summary screenshot)
(Store performance screenshot)
(Product Replacement Recommendations screenshot)

---

## Future Improvements

- Machine learning recommendation model
- Real-time streaming data
- Cloud deployment
- Alteryx integration
- KNIME workflow automation
