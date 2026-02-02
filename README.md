# 📊 Online Orders Sales Analysis using Pandas

## 🔍 Project Overview
This project performs an end-to-end data analysis on an online orders dataset using the **Pandas** library.  
The goal is to clean the data, perform exploratory data analysis (EDA), and extract meaningful business insights such as customer spending behavior, monthly sales trends, and category-level performance.

This project demonstrates **real-world data analyst skills** including data cleaning, aggregation, filtering, DateTime handling, and summarization.

---

## 🛠️ Tools & Technologies
- Python 🐍
- Pandas 📊

---

## 📂 Dataset Description
The dataset contains online order information with the following columns:

| Column Name | Description |
|------------|------------|
| OrderID | Unique order identifier |
| Customer | Customer name |
| OrderDate | Date of order |
| Amount | Order amount (₹) |
| Category | Product category |

---

## 🔄 Project Workflow

### 1. Data Creation
- Created a sample online orders dataset using Pandas DataFrame.

### 2. Data Cleaning
- Converted `OrderDate` from string to DateTime.
- Handled missing values in `Amount` using median imputation.

### 3. Exploratory Data Analysis (EDA)
- Inspected data using `head()`, `info()`, and `describe()`.

### 4. Feature Engineering
- Extracted `Year` and `Month` from the order date.

### 5. Analysis & Insights
- Monthly total sales
- Top customer by total spending
- Average order value per category
- High-value orders filtering

---

## 📈 Key Insights
- Certain customers contribute significantly to total revenue.
- Electronics category generates higher average sales.
- Monthly sales show an increasing trend over time.

---

## ▶️ How to Run the Project
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/online-orders-sales-analysis.git
2. Navigate to the project folder:
    cd online-orders-sales-analysis
3. Run the script:
    python sales_analysis.py

🧠 Skills Demonstrated

Pandas,
DataFrame operations,
Data cleaning & preprocessing,
GroupBy aggregations,
DateTime handling,
Sorting & filtering,
Analytical thinking

📌 Author

Nihelesh M U
