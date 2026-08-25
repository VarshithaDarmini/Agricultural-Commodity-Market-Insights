# Agricultural Commodity Market Intelligence

## Project Overview

Agricultural commodity prices vary significantly across commodities, markets, states, and time periods. Understanding these variations can help identify high-value commodities, price volatility, market-level differences, and opportunities for better procurement and market planning.

This project is an end-to-end data analytics solution developed to analyze agricultural commodity market prices and convert raw market data into meaningful business insights.

The project follows a complete analytics workflow:

**Data Collection → Data Cleaning → Exploratory Data Analysis → SQL Analysis → Data Modeling & Measures → Power BI Dashboard → Business Insights & Recommendations**

The analysis combines Python, SQL, and Power BI to demonstrate how raw agricultural market data can be transformed into an interactive decision-support solution.

---

# Data Source

The dataset used in this project was obtained from **AGMARKNET (Agricultural Marketing Information Network)**, an Indian government agricultural market information platform.

The data contains market-level information related to agricultural commodities, including market names, commodities, varieties, grades, arrival dates, minimum prices, maximum prices, and modal prices.

AGMARKNET provides agricultural market information that can be used to understand commodity arrivals and prices across different agricultural markets in India.

---

# Business Problem

Agricultural market data contains a large number of records across different commodities, markets, states, and price levels. Looking at raw records alone makes it difficult to identify important pricing patterns.

The objective of this project is to answer questions such as:

- Which commodities have the highest market prices?
- Which commodities show the highest price volatility?
- Which states have higher average modal prices?
- Which markets have higher average modal prices?
- How large is the difference between minimum and maximum prices?
- Which commodity categories contribute most to the market?
- Which markets and commodities may require closer monitoring?
- How can the analysis support procurement and market decisions?

---

# Project Objectives

The main objectives of the project are:

- Clean and prepare agricultural market price data.
- Perform exploratory data analysis using Python.
- Store and analyze the data using SQL.
- Perform data-quality validation.
- Calculate important price-related metrics.
- Analyze commodity, state, and market-level price differences.
- Measure price volatility and price ranges.
- Analyze commodity-category contribution.
- Build an interactive Power BI dashboard.
- Convert analytical findings into business insights and recommendations.

---

# End-to-End Project Workflow

## 1. Data Collection

The agricultural market price dataset was collected from AGMARKNET.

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

The raw dataset was retained separately before performing transformations and analysis.

---

# 2. Data Cleaning & Preparation — Python

Python was used as the first stage of data preparation.

The data-cleaning process included:

- Inspecting the dataset structure
- Checking data types
- Handling missing values
- Removing or identifying duplicate records
- Standardizing column names
- Converting date fields into appropriate date formats
- Validating numerical price fields
- Checking for invalid or inconsistent values
- Creating cleaned and processed data for further analysis

The main Python libraries used were:

- Pandas
- NumPy
- Matplotlib
- Seaborn

This stage ensured that the dataset was suitable for SQL analysis and dashboard development.

---

# 3. Exploratory Data Analysis — Python

After cleaning the data, exploratory data analysis was performed to understand the underlying patterns.

The analysis focused on:

- Commodity price distributions
- Minimum, maximum, and modal prices
- Commodity-level price differences
- State-level price variations
- Market-level price variations
- Price ranges
- Price volatility
- Commodity-category distribution

EDA helped identify important patterns before building the final analytical model and dashboard.

---

# 4. SQL Database Development

SQL was used to create a structured database and perform analytical queries.

The SQL workflow included:

### Database Creation

A database was created to store the agricultural market price data.

### Table Creation

A structured table was created with fields such as:

- Market
- Commodity
- Variety
- Grade
- Arrival_Date
- Min_Price
- Max_Price
- Modal_Price

### Data Loading

The cleaned dataset was loaded into the SQL table.

### Data Quality Analysis

SQL queries were used to check:

- Total number of records
- Missing values
- Duplicate records
- Invalid price values
- Price consistency
- Data completeness

---

# 5. SQL Business Analysis

SQL was then used to answer business questions from the dataset.

Examples of analysis include:

- Average modal price by commodity
- Highest-priced commodities
- Lowest-priced commodities
- Average prices by state
- Average prices by market
- Maximum and minimum price comparisons
- Price spread analysis
- Commodity ranking
- Market ranking
- Category-level analysis

Advanced SQL queries were also used to derive analytical insights from the data.

---

# 6. Analytical Measures & Derived Metrics

Additional analytical measures were created to make the data more useful for dashboard analysis.

Important metrics include:

### Average Modal Price

Used to understand the typical market price of a commodity.

### Price Range

Calculated using the difference between maximum and minimum prices.

**Price Range = Maximum Price − Minimum Price**

### Modal Price Spread

Used to understand the difference between modal price levels across the available price information.

### Price Volatility

Used to identify commodities showing greater variation in their market prices.

### Commodity Rank

Used to rank commodities based on relevant price measures.

### State Rank

Used to compare states based on average price performance.

### Category Share %

Used to understand the contribution of different commodity categories.

---

# 7. Power BI Dashboard Development

Power BI was used to transform the analytical results into an interactive dashboard.

The dashboard contains **three pages**, with each page serving a different analytical purpose.

---

# Page 1 — Agricultural Commodity Market Intelligence

The first page provides an overall view of the agricultural commodity market.

It includes:

- Maximum Modal Price
- Average Modal Price
- Total Records
- Average Modal Price by State
- Average Modal Price by Commodity Category
- Commodity-level price analysis
- Price range analysis
- Market-level price analysis
- Interactive State, Year, and Commodity filters

This page allows users to quickly understand the overall market and dynamically explore the data.

---

# Page 2 — Commodity & Price Analysis

The second page focuses on detailed price analysis.

It includes:

### Average Modal Price by Commodity

Used to compare the typical modal prices of major commodities.

### Average Maximum & Minimum Price

Shows the difference between maximum and minimum market prices across commodities.

### Average Modal Price by State

Used to identify states with relatively higher average modal prices.

### Price Volatility by Commodity

Highlights commodities with greater price variation.

### Average Modal Price by Commodity Category

Compares average prices across major commodity categories.

### Modal Price Spread by Commodity

Helps identify commodities with larger price differences.

This page provides a deeper understanding of commodity and pricing behavior.

---

# Page 3 — Market Insights & Decision Support

The third page converts the analytical results into concise business insights.

The dashboard highlights:

- **Highest-priced commodity:** Mentha Oil
- **Most volatile commodity:** Jasmine
- **Highest-priced state:** NCT of Delhi
- **Top market by average modal price:** Jalaun APMC
- **Commodity-category share**
- **Top 10 markets by average modal price**

The page also contains a **Key Market Insights & Recommendations** section.

### Key Insights

- Mentha Oil has the highest observed price among the analyzed commodities.
- Jasmine shows the highest price volatility in the analysis.
- NCT of Delhi records the highest average modal price among the analyzed states.
- Jalaun APMC records the highest average modal price among the displayed top markets.
- Commodity categories contribute differently to the overall market.

### Recommendations

- Monitor highly volatile commodities closely to understand market risk.
- Compare market-level prices before procurement decisions.
- Use state-wise and commodity-wise comparisons to identify high-value opportunities.
- Track category-level market share for market planning and analysis.

---

# Key Findings

The analysis revealed significant differences in agricultural commodity prices across commodities, states, and markets.

Some of the major findings include:

- **Mentha Oil** emerged as the highest-priced commodity in the analysis.
- **Jasmine** showed the highest price volatility.
- **NCT of Delhi** recorded the highest average modal price among the analyzed states.
- **Jalaun APMC** recorded the highest average modal price among the top markets displayed in the dashboard.
- Commodity categories show different levels of contribution to the overall market.
- Price ranges and modal price spreads vary considerably across commodities.

These findings demonstrate the importance of analyzing agricultural prices at multiple levels rather than relying only on overall averages.

---

# Business Value

The project demonstrates how agricultural market data can be converted into actionable information.

The dashboard can support:

- Market price comparison
- Procurement planning
- Commodity monitoring
- Identification of high-value commodities
- Identification of volatile commodities
- State-level market comparison
- Market-level performance analysis
- Category-level market analysis

The solution is designed as a **decision-support dashboard**, rather than simply a collection of charts.

---

# Tools & Technologies

| Technology | Purpose |
|---|---|
| Python | Data cleaning and exploratory analysis |
| Pandas | Data manipulation |
| NumPy | Numerical analysis |
| Matplotlib | Data visualization |
| Seaborn | Exploratory visualization |
| SQL | Database creation and analytical queries |
| Power BI | Interactive dashboard and visualization |
| Excel | Supporting data preparation |
| Git & GitHub | Version control and project documentation |

---

# Skills Demonstrated

- Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis
- Python
- Pandas
- NumPy
- SQL
- Database Management
- Data Quality Validation
- Business Analysis
- Data Visualization
- Power BI
- Dashboard Development
- KPI Development
- Data Interpretation
- Business Insight Generation
- Decision Support
- Git & GitHub

---

# Project Outcome

This project demonstrates a complete data analytics lifecycle, starting from raw agricultural market data and ending with an interactive business intelligence solution.

The combination of **Python, SQL, and Power BI** demonstrates the ability to:

1. Prepare and validate raw data.
2. Explore and understand the dataset.
3. Build structured analytical queries.
4. Create meaningful analytical metrics.
5. Design interactive dashboards.
6. Interpret data from a business perspective.
7. Communicate insights and recommendations clearly.

The final solution transforms agricultural market price data into a practical **Market Intelligence and Decision Support Dashboard**.