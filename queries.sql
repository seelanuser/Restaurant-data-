-- Q1: Top 10 cities by restaurant count
SELECT city, COUNT(*) AS restaurant_count FROM restaurants GROUP BY city ORDER BY restaurant_count DESC LIMIT 10;

-- Q2: Average rating by cuisine
SELECT cuisine, ROUND(AVG(rating), 2) AS avg_rating, COUNT(*) AS restaurants FROM restaurants GROUP BY cuisine ORDER BY avg_rating DESC;

-- Q3: Cost for two vs rating (price bands)
SELECT CASE WHEN cost_for_two < 300 THEN '1. Budget (<300)' WHEN cost_for_two < 600 THEN '2. Mid (300-599)' WHEN cost_for_two < 1000 THEN '3. Premium (600-999)' ELSE '4. Luxury (1000+)' END AS price_band,
       ROUND(AVG(rating), 2) AS avg_rating, COUNT(*) AS restaurants
FROM restaurants GROUP BY price_band ORDER BY price_band;

-- Q4: Best cuisine in each city (avg rating, min 5 restaurants)
SELECT city, cuisine, ROUND(AVG(rating), 2) AS avg_rating, COUNT(*) AS restaurants FROM restaurants GROUP BY city, cuisine HAVING COUNT(*) >= 5 ORDER BY city, avg_rating DESC;

-- Q5: Does online delivery help ratings?
SELECT online_delivery, ROUND(AVG(rating), 2) AS avg_rating, ROUND(AVG(votes), 0) AS avg_votes FROM restaurants GROUP BY online_delivery;
