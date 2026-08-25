USE agricultural_market_insights;

-- =========================================================
-- AGRICULTURAL COMMODITY MARKET INSIGHTS
-- BASIC BUSINESS ANALYSIS
-- =========================================================


-- 1. TOP 10 COMMODITIES BY AVERAGE MODAL PRICE
SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Average_Modal_Price DESC
LIMIT 10;


-- 2. TOP 10 COMMODITIES BY NUMBER OF MARKET RECORDS
SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Record_Count
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
ORDER BY Record_Count DESC
LIMIT 10;


-- 3. AVERAGE PRICE BY STATE
SELECT
    State,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price,
    ROUND(MIN(Modal_Price), 2) AS Minimum_Modal_Price,
    ROUND(MAX(Modal_Price), 2) AS Maximum_Modal_Price
FROM agricultural_market_prices
GROUP BY State
ORDER BY Average_Modal_Price DESC;


-- 4. TOP 10 STATES BY AVERAGE PRICE
SELECT
    State,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY State
HAVING COUNT(*) >= 10
ORDER BY Average_Modal_Price DESC
LIMIT 10;


-- 5. AVERAGE PRICE BY COMMODITY CATEGORY
SELECT
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Commodity_Category
ORDER BY Average_Modal_Price DESC;


-- 6. AVERAGE PRICE BY MARKET
SELECT
    Market,
    State,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Market, State
HAVING COUNT(*) >= 5
ORDER BY Average_Modal_Price DESC
LIMIT 15;


-- 7. PRICE RANGE ANALYSIS
SELECT
    Commodity_Category,
    ROUND(AVG(Price_Range), 2) AS Average_Price_Range,
    ROUND(AVG(Price_Range_Percentage), 2) AS Average_Range_Percentage
FROM agricultural_market_prices
GROUP BY Commodity_Category
ORDER BY Average_Range_Percentage DESC;


-- 8. MOST PRICE-VOLATILE COMMODITIES
SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Price_Range_Percentage), 2) AS Average_Price_Range_Percentage
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Average_Price_Range_Percentage DESC
LIMIT 15;


-- 9. LOWEST PRICED COMMODITIES
SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Average_Modal_Price ASC
LIMIT 10;


-- 10. HIGHEST PRICED INDIVIDUAL RECORDS
SELECT
    State,
    District,
    Market,
    Commodity,
    Commodity_Category,
    Arrival_Date,
    Modal_Price
FROM agricultural_market_prices
ORDER BY Modal_Price DESC
LIMIT 20;


-- 11. STATE + CATEGORY ANALYSIS
SELECT
    State,
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY State, Commodity_Category
ORDER BY State, Average_Modal_Price DESC;


-- 12. MARKET COVERAGE BY STATE
SELECT
    State,
    COUNT(DISTINCT District) AS District_Count,
    COUNT(DISTINCT Market) AS Market_Count,
    COUNT(DISTINCT Commodity) AS Commodity_Count,
    COUNT(*) AS Total_Records
FROM agricultural_market_prices
GROUP BY State
ORDER BY Total_Records DESC;


-- 13. COMMODITY PRICE SUMMARY
SELECT
    Commodity,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Min_Price), 2) AS Average_Min_Price,
    ROUND(AVG(Max_Price), 2) AS Average_Max_Price,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Commodity
HAVING COUNT(*) >= 5
ORDER BY Average_Modal_Price DESC
LIMIT 20;


-- 14. OVERALL MARKET SUMMARY
SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT State) AS Total_States,
    COUNT(DISTINCT District) AS Total_Districts,
    COUNT(DISTINCT Market) AS Total_Markets,
    COUNT(DISTINCT Commodity) AS Total_Commodities,
    ROUND(AVG(Modal_Price), 2) AS Overall_Average_Price,
    ROUND(MIN(Modal_Price), 2) AS Overall_Minimum_Price,
    ROUND(MAX(Modal_Price), 2) AS Overall_Maximum_Price
FROM agricultural_market_prices;