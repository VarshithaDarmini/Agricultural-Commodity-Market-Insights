USE agricultural_market_insights;

DROP TABLE IF EXISTS agricultural_market_prices;

CREATE TABLE agricultural_market_prices (
    Record_ID INT AUTO_INCREMENT PRIMARY KEY,

    State VARCHAR(100),
    District VARCHAR(150),
    Market VARCHAR(150),
    Commodity VARCHAR(150),
    Variety VARCHAR(200),
    Grade VARCHAR(100),

    Arrival_Date DATE,

    Min_Price DECIMAL(15,2),
    Max_Price DECIMAL(15,2),
    Modal_Price DECIMAL(15,2),

    Price_Range DECIMAL(15,2),
    Price_Range_Percentage DECIMAL(15,2),

    Year INT,
    Month INT,
    Month_Name VARCHAR(20),
    Quarter INT,
    Day INT,
    Day_Name VARCHAR(20),

    Commodity_Category VARCHAR(50)
);

CREATE INDEX idx_state
ON agricultural_market_prices(State);

CREATE INDEX idx_market
ON agricultural_market_prices(Market);

CREATE INDEX idx_commodity
ON agricultural_market_prices(Commodity);

CREATE INDEX idx_category
ON agricultural_market_prices(Commodity_Category);

CREATE INDEX idx_arrival_date
ON agricultural_market_prices(Arrival_Date);