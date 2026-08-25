USE agricultural_market_insights;

-- =========================================================
-- 07 ADVANCED ANALYSIS
-- AGRICULTURAL COMMODITY MARKET INSIGHTS
-- =========================================================


-- 1. TOP 10 COMMODITIES BY PRICE VOLATILITY
SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Price,
    ROUND(STDDEV(Modal_Price), 2) AS Price_Std_Deviation,
    ROUND(AVG(Price_Range_Percentage), 2) AS Avg_Range_Percentage
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Price_Std_Deviation DESC
LIMIT 10;


-- 2. TOP 10 MARKETS BY AVERAGE PRICE
SELECT
    State,
    District,
    Market,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Price
FROM agricultural_market_prices
GROUP BY State, District, Market
HAVING COUNT(*) >= 5
ORDER BY Average_Price DESC
LIMIT 10;


-- 3. TOP 10 COMMODITIES BY PRICE RANGE
SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Price_Range), 2) AS Average_Price_Range,
    ROUND(AVG(Price_Range_Percentage), 2) AS Average_Range_Percentage
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Average_Price_Range DESC
LIMIT 10;


-- 4. STATE PRICE COMPARISON
SELECT
    State,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Price,
    ROUND(MIN(Modal_Price), 2) AS Minimum_Price,
    ROUND(MAX(Modal_Price), 2) AS Maximum_Price
FROM agricultural_market_prices
GROUP BY State
HAVING COUNT(*) >= 10
ORDER BY Average_Price DESC;


-- 5. CATEGORY CONTRIBUTION
SELECT
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM agricultural_market_prices),
        2
    ) AS Percentage_of_Total
FROM agricultural_market_prices
GROUP BY Commodity_Category
ORDER BY Percentage_of_Total DESC;


-- 6. PRICE DIFFERENCE BY CATEGORY
SELECT
    Commodity_Category,
    ROUND(MIN(Modal_Price), 2) AS Lowest_Price,
    ROUND(MAX(Modal_Price), 2) AS Highest_Price,
    ROUND(
        MAX(Modal_Price) - MIN(Modal_Price),
        2
    ) AS Price_Difference
FROM agricultural_market_prices
GROUP BY Commodity_Category
ORDER BY Price_Difference DESC;


-- 7. TOP COMMODITY IN EACH CATEGORY
SELECT
    Commodity_Category,
    Commodity,
    Average_Price
FROM (
    SELECT
        Commodity_Category,
        Commodity,
        ROUND(AVG(Modal_Price), 2) AS Average_Price,
        ROW_NUMBER() OVER (
            PARTITION BY Commodity_Category
            ORDER BY AVG(Modal_Price) DESC
        ) AS rn
    FROM agricultural_market_prices
    GROUP BY Commodity_Category, Commodity
) ranked
WHERE rn = 1
ORDER BY Average_Price DESC;


-- 8. MARKET AND COMMODITY PRICE COMPARISON
SELECT
    Market,
    Commodity,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Min_Price), 2) AS Average_Min_Price,
    ROUND(AVG(Max_Price), 2) AS Average_Max_Price,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Market, Commodity
HAVING COUNT(*) >= 5
ORDER BY Average_Modal_Price DESC
LIMIT 20;


-- 9. COMMODITIES ABOVE OVERALL AVERAGE
SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Modal_Price), 2) AS Average_Price
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
   AND AVG(Modal_Price) >
       (
           SELECT AVG(Modal_Price)
           FROM agricultural_market_prices
       )
ORDER BY Average_Price DESC;


-- 10. HIGH VOLATILITY COMMODITIES
SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Record_Count,
    ROUND(AVG(Price_Range_Percentage), 2) AS Volatility_Percentage
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
   AND AVG(Price_Range_Percentage) >= 30
ORDER BY Volatility_Percentage DESC;


-- 11. STATE MARKET COVERAGE
SELECT
    State,
    COUNT(DISTINCT District) AS Districts,
    COUNT(DISTINCT Market) AS Markets,
    COUNT(DISTINCT Commodity) AS Commodities,
    COUNT(*) AS Records
FROM agricultural_market_prices
GROUP BY State
ORDER BY Markets DESC;


-- 12. CATEGORY PRICE RANKING
SELECT
    Commodity_Category,
    ROUND(AVG(Modal_Price), 2) AS Average_Price,
    RANK() OVER (
        ORDER BY AVG(Modal_Price) DESC
    ) AS Price_Rank
FROM agricultural_market_prices
GROUP BY Commodity_Category
ORDER BY Price_Rank;


-- 13. HIGHEST-PRICED MARKET RECORDS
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


-- 14. FINAL BUSINESS SUMMARY
SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT State) AS States,
    COUNT(DISTINCT District) AS Districts,
    COUNT(DISTINCT Market) AS Markets,
    COUNT(DISTINCT Commodity) AS Commodities,
    COUNT(DISTINCT Commodity_Category) AS Categories,
    ROUND(AVG(Modal_Price), 2) AS Average_Market_Price,
    ROUND(STDDEV(Modal_Price), 2) AS Price_Standard_Deviation
FROM agricultural_market_prices;