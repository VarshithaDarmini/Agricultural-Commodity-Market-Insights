# Agricultural Commodity Market Intelligence

An end-to-end data analytics project that analyzes agricultural commodity market prices across commodities, states, and markets to identify pricing patterns, price volatility, market differences, and actionable business insights.

## 📌 Project Overview

Agricultural commodity prices can vary considerably across different commodities, states, and markets. This project transforms raw agricultural market data into meaningful insights that can support market comparison, commodity monitoring, and procurement-related decision-making.

The project follows a complete analytics workflow:

**Data Collection → Data Cleaning → Exploratory Data Analysis → SQL Analysis → Power BI → Business Insights**

## 📊 Data Source

The dataset was obtained from **AGMARKNET (Agricultural Marketing Information Network)**, an Indian government agricultural market information platform.

The dataset contains information such as:

- Market
- Commodity
- Variety
- Grade
- Arrival Date
- Minimum Price
- Maximum Price
- Modal Price
- State
- District
- Commodity Category

## 🎯 Objectives

- Clean and prepare agricultural market data.
- Perform exploratory data analysis.
- Analyze commodity, state, and market-level prices.
- Identify high-priced and highly volatile commodities.
- Analyze minimum, maximum, and modal prices.
- Compare price differences across markets and states.
- Analyze commodity-category contribution.
- Build an interactive Power BI dashboard.
- Generate business insights and recommendations.

## 🔄 End-to-End Workflow

### 1. Data Cleaning — Python

Python was used to inspect, clean, validate, and prepare the raw dataset.

Key activities included:

- Data type validation
- Missing-value analysis
- Duplicate checks
- Column standardization
- Date conversion
- Numerical data validation
- Data consistency checks

**Libraries:** Pandas, NumPy, Matplotlib, Seaborn

### 2. Exploratory Data Analysis

EDA was performed to understand:

- Commodity price distributions
- Minimum, maximum, and modal prices
- State-wise price variations
- Market-wise price variations
- Price ranges
- Price volatility
- Commodity-category distribution

### 3. SQL Analysis

SQL was used for database development, data-quality validation, and analytical queries.

The analysis included:

- Database and table creation
- Data loading
- Missing and duplicate checks
- Price validation
- Average price analysis
- Commodity and state rankings
- Market comparisons
- Price-spread analysis
- Advanced analytical queries

### 4. Power BI Dashboard

Power BI was used to build an interactive three-page dashboard with DAX measures, KPI cards, analytical charts, filters, and decision-support insights.

## 📈 Dashboard Pages

### Page 1 — Agricultural Commodity Market Intelligence

Provides an overall view of the agricultural market using:

- Key performance indicators
- State-wise price analysis
- Commodity analysis
- Category analysis
- Market-level comparisons
- Interactive State, Year, and Commodity filters

### Page 2 — Commodity & Price Analysis

Provides detailed pricing analysis through:

- Average modal price by commodity
- Average maximum and minimum prices
- State-wise average modal prices
- Price volatility
- Commodity-category analysis
- Modal price spread

### Page 3 — Market Insights & Decision Support

Focuses on converting analysis into actionable insights.

Key highlights include:

- Highest-priced commodity
- Most volatile commodity
- Highest-priced state
- Top markets by average modal price
- Commodity-category share
- Market insights and recommendations

## 💡 Key Insights

- **Highest-priced commodity:** Mentha Oil
- **Most volatile commodity:** Jasmine
- **Highest-priced state:** NCT of Delhi
- **Top market by average modal price:** Jalaun APMC

The analysis also demonstrates significant variation in prices and price spreads across commodities, states, and markets.

## 📐 Key Analytical Measures

The Power BI model includes measures such as:

- Average Modal Price
- Average Maximum Price
- Average Minimum Price
- Price Volatility
- Modal Price Spread
- Price Range
- Commodity Rank
- State Rank
- Category Share %

These measures enable dynamic analysis and interactive filtering within the dashboard.

## 💼 Business Value

The project can support:

- Market price comparison
- Commodity monitoring
- Procurement planning
- Identification of high-value commodities
- Identification of volatile commodities
- State-level market comparison
- Market-level evaluation
- Category-level analysis

The dashboard focuses on transforming raw data into **decision-support insights rather than simply displaying charts**.

## 🛠️ Tools & Technologies

| Technology | Purpose |
|---|---|
| Python | Data Cleaning & EDA |
| Pandas | Data Manipulation |
| NumPy | Numerical Analysis |
| Matplotlib | Visualization |
| Seaborn | Exploratory Visualization |
| SQL | Database & Analytical Queries |
| Power BI | Dashboard & Data Visualization |
| Excel | Supporting Data Preparation |
| Git & GitHub | Version Control |

## 🚀 Skills Demonstrated

- Data Cleaning & Preprocessing
- Exploratory Data Analysis
- Python
- SQL
- Data Quality Validation
- Analytical Querying
- DAX
- Power BI
- Dashboard Development
- Data Visualization
- Business Analysis
- Data Interpretation
- Insight Generation
- Decision Support

## 📌 Project Outcome

This project demonstrates a complete data analytics lifecycle, from raw agricultural market data to an interactive business intelligence solution.

It combines **Python, SQL, and Power BI** to transform agricultural market data into a practical **Market Intelligence and Decision Support Dashboard**.