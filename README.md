# Week 2 — Real-World Dataset Analysis Using Python

An end-to-end exploratory data analysis project built with Python (`pandas`, `numpy`, `matplotlib`, `seaborn`) on a custom-created **Indian Retail & E-Commerce Sales (2026)** dataset (not downloaded from third-party websites).

## Project Structure

```text
retail_sales_raw.csv                 # Raw custom dataset (522 rows, includes missing values & duplicates)
retail_sales_cleaned.csv             # Cleaned dataset (500 unique rows, 0 nulls)
pattern1_category_revenue.png        # Chart 1: Category Revenue vs. Units Sold
pattern2_monthly_payment_trends.png  # Chart 2: Monthly Revenue Trend & Payment Method Share
Week_2_Dataset_Analysis.ipynb        # Google Colab / Jupyter Notebook with outputs
analysis.py                          # Standalone Python script to reproduce everything
requirements.txt
README.md
```

## Dataset Overview

- **Source:** Custom synthetic dataset generated specifically for this project (`retail_sales_raw.csv`).
- **Size:** 522 raw rows × 13 columns → **500 unique cleaned rows**.
- **Columns:** `order_id`, `order_date`, `city`, `region`, `customer_segment`, `category`, `product_name`, `quantity`, `unit_price_inr`, `discount_pct`, `payment_method`, `shipping_days`, `customer_rating`.
- **Derived Columns (after cleaning):** `month`, `month_num`, `month_name`, `gross_sales_inr`, `net_sales_inr`.

## Data Cleaning Summary

1. **Duplicate removal:** Found and dropped **22 exact duplicate rows**.
2. **Missing values handled:**
   - `discount_pct` (19 nulls) → filled with **median**
   - `customer_rating` (26 nulls) → filled with **median**
   - `shipping_days` (14 nulls) → filled with **median**
   - `payment_method` (12 nulls) → filled with **mode**
   - `city` (10 nulls) → filled with `'Unknown'`
3. **Final check:** **0 missing values** and **0 duplicate rows**.

## Key Patterns Found (`filter`, `sort_values`, `groupby`)

1. **Revenue vs. Volume Split by Category:**
   **Electronics** drives the highest net revenue at **₹926,513.33** (**48.4%** of total ₹1,913,261.02 sales) due to higher ticket prices, whereas **Groceries** leads in unit volume (**235 units sold**).
2. **Payment Method & City Concentration:**
   **UPI** dominates transactions with **218 orders (43.6%)**, and **Mumbai** leads all cities in net revenue (**₹369,930.94**). Filtering for high-value orders (`net_sales_inr >= 5000`) isolates **94 orders**.
3. **Q4 Festive Season Surge:**
   Average monthly revenue in **Q4 (Oct–Dec)** rises **+58.6%** above the Q1–Q3 monthly average, peaking in **Nov 2026** (**₹249,050.18**).

## Visualizations

### Pattern 1: Category Revenue vs. Units Sold
![Category Revenue vs Units Sold](pattern1_category_revenue.png)

### Patterns 2 & 3: Monthly Revenue Trend & Payment Method Share
![Monthly Revenue Trend and Payment Method Share](pattern2_monthly_payment_trends.png)

## How to Run

### Locally
```bash
pip install -r requirements.txt
python analysis.py
```

### In Google Colab
1. Open [Google Colab](https://colab.research.google.com/).
2. Upload `Week_2_Dataset_Analysis.ipynb`.
3. Upload `retail_sales_raw.csv` in the same Colab directory.
4. Run all cells.
