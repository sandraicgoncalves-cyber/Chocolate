-- =====================================================================
-- queries.sql - analysis queries for the chocolate gift project
--
-- Business question: we are a corporate gifting company. Which makers,
-- and which cocoa percentage and recipe, are reliably premium?
-- Premium = rating 3.5 or higher on the 1-5 Flavors of Cacao scale
-- (the reviewer's "Highly Recommended" level).
-- H1: pure recipes score higher than bars with lecithin or vanilla (Q4)
-- H2: around 70% cocoa scores better than very dark bars, over 85% (Q3)
-- Tables: bars, companies, origins   (database: cacao)
--
-- Each query has a "-- @name:" line. We ran each query in MySQL Workbench
-- and exported the result grid to data/results/<name>.csv, which the
-- report notebook reads.
-- =====================================================================

USE cacao;

-- ---------------------------------------------------------------------
-- EXPLORATION
-- ---------------------------------------------------------------------

-- Quick look at the tables
SELECT * FROM companies LIMIT 15;
SELECT * FROM origins   LIMIT 15;
SELECT * FROM bars      LIMIT 15;

-- @name: q0_overview
-- Size of the dataset and the overall benchmark the other queries use
-- Uses: COUNT, COUNT DISTINCT, AVG, MIN/MAX
SELECT COUNT(*)                            AS n_bars,
       COUNT(DISTINCT company_id)          AS n_companies,
       COUNT(DISTINCT origin_id)           AS n_origins,
       MIN(review_year)                    AS first_year,
       MAX(review_year)                    AS last_year,
       ROUND(AVG(rating), 2)               AS avg_rating,
       ROUND(100 * AVG(rating >= 3.5), 1)  AS pct_premium
FROM bars;


-- ---------------------------------------------------------------------
-- @name: q1_consistent_makers
-- Q1. Which makers CONSISTENTLY produce better-than-average chocolate?
-- (at least 5 reviewed bars, average rating above the overall average)
-- Uses: JOIN, GROUP BY, HAVING, subquery, ORDER BY, LIMIT
-- ---------------------------------------------------------------------
SELECT c.company_name,
       c.company_location,
       COUNT(*)                AS n_bars,
       ROUND(AVG(b.rating), 2) AS avg_rating,
       SUM(b.rating >= 3.5)    AS premium_bars
FROM bars AS b
JOIN companies AS c ON b.company_id = c.company_id
GROUP BY c.company_id, c.company_name, c.company_location
HAVING COUNT(*) >= 5
   AND AVG(b.rating) > (SELECT AVG(rating) FROM bars)
ORDER BY avg_rating DESC
LIMIT 15;


-- @name: q1_count_consistent_makers
-- Q1b. How many makers pass the Q1 test? (same rules, no LIMIT)
-- Uses: subquery in FROM, COUNT
SELECT COUNT(*) AS n_makers_above_average
FROM (
    SELECT company_id
    FROM bars
    GROUP BY company_id
    HAVING COUNT(*) >= 5
       AND AVG(rating) > (SELECT AVG(rating) FROM bars)
) AS consistent_makers;

-- The small group of makers consistently excellent 
SELECT c.company_name,
       COUNT(*)                AS n_bars,
       ROUND(AVG(b.rating), 2) AS avg_rating
FROM bars AS b
JOIN companies AS c ON b.company_id = c.company_id
WHERE c.company_name IN ('Cacao Sampaka', 'Patric', 'Idilio', 'Chokola', 'Benoit Nihant', 'Qantu', 'Soma')
GROUP BY c.company_name;


-- ---------------------------------------------------------------------
-- @name: q2_bean_origins
-- Q2. Which bean-origin countries give the best-rated bars?
-- (only countries with at least 10 bars, so the average is reliable)
-- Uses: JOIN, GROUP BY, HAVING, ORDER BY
-- ---------------------------------------------------------------------
SELECT o.origin_country,
       COUNT(*)                             AS n_bars,
       ROUND(AVG(b.rating), 2)              AS avg_rating,
       ROUND(100 * AVG(b.rating >= 3.5), 1) AS pct_premium
FROM bars AS b
JOIN origins AS o ON b.origin_id = o.origin_id
GROUP BY o.origin_country
HAVING COUNT(*) >= 10
ORDER BY avg_rating DESC;


-- ---------------------------------------------------------------------
-- @name: q3_cocoa_bands
-- Q3. Which cocoa percentage gives the best chocolate?  (Hypothesis H2)
-- Uses: CASE, GROUP BY, ORDER BY
-- ---------------------------------------------------------------------
SELECT CASE
           WHEN cocoa_percent < 65  THEN 'a) under 65%'
           WHEN cocoa_percent <= 75 THEN 'b) 65-75%'
           WHEN cocoa_percent <= 85 THEN 'c) 76-85%'
           ELSE                          'd) over 85%'
       END                                AS cocoa_band,
       COUNT(*)                           AS n_bars,
       ROUND(AVG(rating), 2)              AS avg_rating,
       ROUND(100 * AVG(rating >= 3.5), 1) AS pct_premium
FROM bars
GROUP BY cocoa_band
ORDER BY cocoa_band;


-- ---------------------------------------------------------------------
-- @name: q4_pure_vs_additives
-- Q4. Do "pure" recipes score better than bars with additives?  (Hypothesis H1)
-- Additives = lecithin (L) or vanilla (V) in the ingredients list
-- Uses: CASE, LIKE, WHERE / NULL handling, GROUP BY
-- ---------------------------------------------------------------------
SELECT CASE
           WHEN ingredients IS NULL OR ingredients = ''           THEN 'unknown'
           WHEN ingredients LIKE '%L%' OR ingredients LIKE '%V%' THEN 'with lecithin/vanilla'
           ELSE                                                       'pure recipe'
       END                                AS recipe,
       COUNT(*)                           AS n_bars,
       ROUND(AVG(rating), 2)              AS avg_rating,
       ROUND(100 * AVG(rating >= 3.5), 1) AS pct_premium
FROM bars
GROUP BY recipe
ORDER BY avg_rating DESC;


-- ---------------------------------------------------------------------
-- @name: q5_recommended_bars
-- Q5. Recommendation: recent bars (2018+) that pass BOTH buying rules
--   Rule 1 - good rating: rated 3.5+ by a proven maker
--            (5+ bars and an above-average score, the makers from Q1)
--   Rule 2 - quality beans: 65-75% cocoa and a pure recipe
--            (no lecithin L, no vanilla V)
-- Uses: JOIN (3 tables), WHERE filters, LIKE, subquery with IN, ORDER BY
-- ---------------------------------------------------------------------
SELECT c.company_name,
       c.company_location,
       o.origin_country,
       b.bar_name,
       b.cocoa_percent,
       b.ingredients,
       b.rating,
       b.review_year
FROM bars AS b
JOIN companies AS c ON b.company_id = c.company_id
JOIN origins   AS o ON b.origin_id  = o.origin_id
WHERE b.review_year >= 2018
  AND b.rating >= 3.5
  AND b.cocoa_percent BETWEEN 65 AND 75
  AND b.ingredients <> ''
  AND b.ingredients NOT LIKE '%L%'
  AND b.ingredients NOT LIKE '%V%'
  AND b.company_id IN (
        SELECT company_id
        FROM bars
        GROUP BY company_id
        HAVING COUNT(*) >= 5
           AND AVG(rating) > (SELECT AVG(rating) FROM bars)
      )
ORDER BY b.rating DESC, b.review_year DESC, c.company_name;


SELECT c.company_name,
       COUNT(*)                AS n_bars,
       ROUND(AVG(b.rating), 2) AS avg_rating
FROM bars AS b
JOIN companies AS c ON b.company_id = c.company_id
WHERE c.company_name IN ('Cacao Sampaka', 'Qantu', 'Soma')
GROUP BY c.company_name;