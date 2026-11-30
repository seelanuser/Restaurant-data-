-- MySQL: create DB, table, import, and clean
CREATE DATABASE IF NOT EXISTS zomato_db;
USE zomato_db;

CREATE TABLE restaurants (
    restaurant_id INT,
    name VARCHAR(100),
    city VARCHAR(50),
    cuisine VARCHAR(50),
    cost_for_two INT,
    rating DECIMAL(2,1),
    votes INT,
    online_delivery VARCHAR(3)
);

-- Import: Workbench -> right-click table -> Table Data Import Wizard -> data/zomato.csv
-- (or) LOAD DATA LOCAL INFILE 'data/zomato.csv' INTO TABLE restaurants
--      FIELDS TERMINATED BY ',' IGNORE 1 LINES;

-- CLEAN 1: remove duplicate rows (keep one per restaurant_id) - MySQL 8+
DELETE FROM restaurants WHERE (restaurant_id, name) IN (
  SELECT restaurant_id, name FROM (
    SELECT restaurant_id, name, ROW_NUMBER() OVER (PARTITION BY restaurant_id ORDER BY restaurant_id) rn
    FROM restaurants) t WHERE rn > 1);
-- NOTE: if your MySQL complains, use: CREATE TABLE r2 AS SELECT DISTINCT * FROM restaurants;

-- CLEAN 2: handle NULL ratings
DELETE FROM restaurants WHERE rating IS NULL;
