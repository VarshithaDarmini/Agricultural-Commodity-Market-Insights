USE agricultural_market_insights;

LOAD DATA LOCAL INFILE
'data/processed/cleaned_market_prices.csv'
INTO TABLE agricultural_market_prices
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    State,
    District,
    Market,
    Commodity,
    Variety,
    Grade,
    Arrival_Date,
    Min_Price,
    Max_Price,
    Modal_Price
);

SELECT COUNT(*) AS Total_Records
FROM agricultural_market_prices;