USE agricultural_market_insights;

-- =========================================================
-- AGRICULTURAL COMMODITY MARKET INSIGHTS
-- BUSINESS ANALYSIS
-- =========================================================


-- =========================================================
-- 1. OVERALL MARKET SUMMARY
-- =========================================================

SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT State) AS States,
    COUNT(DISTINCT District) AS Districts,
    COUNT(DISTINCT Market) AS Markets,
    COUNT(DISTINCT Commodity) AS Commodities,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price,
    ROUND(MIN(Modal_Price), 2) AS Minimum_Modal_Price,
    ROUND(MAX(Modal_Price), 2) AS Maximum_Modal_Price
FROM agricultural_market_prices;


-- =========================================================
-- 2. CATEGORY PERFORMANCE
-- =========================================================

SELECT
    Commodity_Category,
    COUNT(*) AS Records,
    COUNT(DISTINCT Commodity) AS Unique_Commodities,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price,
    ROUND(MIN(Modal_Price), 2) AS Minimum_Price,
    ROUND(MAX(Modal_Price), 2) AS Maximum_Price
FROM agricultural_market_prices
GROUP BY Commodity_Category
ORDER BY Average_Modal_Price DESC;


-- =========================================================
-- 3. TOP 15 COMMODITIES BY AVERAGE MODAL PRICE
-- =========================================================

SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Records,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Average_Modal_Price DESC
LIMIT 15;


-- =========================================================
-- 4. BOTTOM 15 COMMODITIES BY AVERAGE MODAL PRICE
-- =========================================================

SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Records,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Average_Modal_Price ASC
LIMIT 15;


-- =========================================================
-- 5. MOST FREQUENTLY REPORTED COMMODITIES
-- =========================================================

SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Record_Count
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
ORDER BY Record_Count DESC
LIMIT 15;


-- =========================================================
-- 6. STATE-WISE MARKET ANALYSIS
-- =========================================================

SELECT
    State,
    COUNT(*) AS Records,
    COUNT(DISTINCT Market) AS Markets,
    COUNT(DISTINCT Commodity) AS Commodities,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price,
    ROUND(MIN(Modal_Price), 2) AS Minimum_Price,
    ROUND(MAX(Modal_Price), 2) AS Maximum_Price
FROM agricultural_market_prices
GROUP BY State
ORDER BY Average_Modal_Price DESC;


-- =========================================================
-- 7. TOP STATES BY MARKET COVERAGE
-- =========================================================

SELECT
    State,
    COUNT(DISTINCT Market) AS Number_of_Markets,
    COUNT(DISTINCT Commodity) AS Number_of_Commodities,
    COUNT(*) AS Records
FROM agricultural_market_prices
GROUP BY State
ORDER BY Number_of_Markets DESC
LIMIT 15;


-- =========================================================
-- 8. MARKET-WISE PRICE ANALYSIS
-- =========================================================

SELECT
    Market,
    State,
    COUNT(*) AS Records,
    COUNT(DISTINCT Commodity) AS Commodities,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price,
    ROUND(MIN(Modal_Price), 2) AS Minimum_Price,
    ROUND(MAX(Modal_Price), 2) AS Maximum_Price
FROM agricultural_market_prices
GROUP BY Market, State
HAVING COUNT(*) >= 5
ORDER BY Average_Modal_Price DESC
LIMIT 20;


-- =========================================================
-- 9. PRICE RANGE BY COMMODITY
-- =========================================================

SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Records,
    ROUND(AVG(Price_Range), 2) AS Average_Price_Range,
    ROUND(AVG(Price_Range_Percentage), 2) AS Average_Range_Percentage
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Average_Range_Percentage DESC
LIMIT 20;


-- =========================================================
-- 10. HIGHEST PRICE VARIABILITY
-- =========================================================

SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Records,
    ROUND(AVG(Modal_Price), 2) AS Average_Price,
    ROUND(STDDEV(Modal_Price), 2) AS Price_Std_Deviation
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Price_Std_Deviation DESC
LIMIT 20;


-- =========================================================
-- 11. STATE + CATEGORY ANALYSIS
-- =========================================================

SELECT
    State,
    Commodity_Category,
    COUNT(*) AS Records,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY State, Commodity_Category
ORDER BY State, Average_Modal_Price DESC;


-- =========================================================
-- 12. MOST EXPENSIVE INDIVIDUAL MARKET RECORDS
-- =========================================================

SELECT
    State,
    District,
    Market,
    Commodity,
    Variety,
    Modal_Price,
    Min_Price,
    Max_Price
FROM agricultural_market_prices
ORDER BY Modal_Price DESC
LIMIT 20;


-- =========================================================
-- 13. LOWEST-PRICED INDIVIDUAL MARKET RECORDS
-- =========================================================

SELECT
    State,
    District,
    Market,
    Commodity,
    Variety,
    Modal_Price,
    Min_Price,
    Max_Price
FROM agricultural_market_prices
WHERE Modal_Price > 0
ORDER BY Modal_Price ASC
LIMIT 20;


-- =========================================================
-- 14. COMMODITIES WITH LARGE PRICE SPREAD
-- =========================================================

SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Records,
    ROUND(MIN(Modal_Price), 2) AS Minimum_Modal_Price,
    ROUND(MAX(Modal_Price), 2) AS Maximum_Modal_Price,
    ROUND(
        MAX(Modal_Price) - MIN(Modal_Price),
        2
    ) AS Price_Spread
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Price_Spread DESC
LIMIT 20;


-- =========================================================
-- 15. MARKET PRICE RANGE ANALYSIS
-- =========================================================

SELECT
    Market,
    State,
    Commodity,
    ROUND(Min_Price, 2) AS Minimum_Price,
    ROUND(Max_Price, 2) AS Maximum_Price,
    ROUND(Modal_Price, 2) AS Modal_Price,
    ROUND(Price_Range, 2) AS Price_Range,
    ROUND(Price_Range_Percentage, 2) AS Price_Range_Percentage
FROM agricultural_market_prices
ORDER BY Price_Range_Percentage DESC
LIMIT 20;


-- =========================================================
-- 16. CATEGORY CONTRIBUTION TO TOTAL RECORDS
-- =========================================================

SELECT
    Commodity_Category,
    COUNT(*) AS Records,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM agricultural_market_prices),
        2
    ) AS Market_Data_Share
FROM agricultural_market_prices
GROUP BY Commodity_Category
ORDER BY Market_Data_Share DESC;


-- =========================================================
-- 17. COMMODITY + STATE PRICE COMPARISON
-- =========================================================

SELECT
    Commodity,
    State,
    COUNT(*) AS Records,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Commodity, State
HAVING COUNT(*) >= 3
ORDER BY Commodity, Average_Modal_Price DESC;


-- =========================================================
-- 18. TOP COMMODITIES WITH HIGH MARKET COVERAGE
-- =========================================================

SELECT
    Commodity,
    Commodity_Category,
    COUNT(DISTINCT State) AS States_Covered,
    COUNT(DISTINCT Market) AS Markets_Covered,
    COUNT(*) AS Records,
    ROUND(AVG(Modal_Price), 2) AS Average_Modal_Price
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 10
ORDER BY Markets_Covered DESC, Records DESC
LIMIT 20;


-- =========================================================
-- 19. PRICE POSITION: MODAL VS MIN/MAX
-- =========================================================

SELECT
    Commodity,
    Commodity_Category,
    COUNT(*) AS Records,
    ROUND(
        AVG(
            (Modal_Price - Min_Price) /
            NULLIF(Max_Price - Min_Price, 0) * 100
        ),
        2
    ) AS Modal_Price_Position_Percent
FROM agricultural_market_prices
GROUP BY Commodity, Commodity_Category
HAVING COUNT(*) >= 5
ORDER BY Modal_Price_Position_Percent DESC
LIMIT 20;


-- =========================================================
-- 20. FINAL BUSINESS INSIGHT TABLE
-- =========================================================

SELECT
    Commodity_Category,
    COUNT(*) AS Records,
    COUNT(DISTINCT Commodity) AS Commodities,
    COUNT(DISTINCT Market) AS Markets,
    ROUND(AVG(Modal_Price), 2) AS Avg_Price,
    ROUND(AVG(Price_Range), 2) AS Avg_Price_Range,
    ROUND(AVG(Price_Range_Percentage), 2) AS Avg_Range_Percentage
FROM agricultural_market_prices
GROUP BY Commodity_Category
ORDER BY Avg_Price DESC;