-- =====================================================================
-- 01_build_relational_tables.sql
-- Turns the flat staging table `cacao_data` (the raw CSV imported with
-- MySQL Workbench's Table Data Import Wizard) into 3 related tables:
--     companies  1 --- *  bars  * --- 1  origins
-- The final result is exported in sql/chocolate_cacao.sql.
-- (The Python alternative for the same step is src/cleaning.py + src/loading.py.)
-- =====================================================================

CREATE DATABASE IF NOT EXISTS cacao;
USE cacao;

DROP TABLE IF EXISTS bars;
DROP TABLE IF EXISTS companies;
DROP TABLE IF EXISTS origins;

-- 1. Companies: one row per maker + location
CREATE TABLE companies (
    company_id       INT NOT NULL AUTO_INCREMENT,
    company_name     TEXT,
    company_location TEXT,
    PRIMARY KEY (company_id)
);

INSERT INTO companies (company_name, company_location)
SELECT DISTINCT TRIM(`Company (Manufacturer)`), TRIM(`Company Location`)
FROM cacao_data
ORDER BY 1, 2;

-- 2. Origins: one row per bean-origin country
CREATE TABLE origins (
    origin_id      INT NOT NULL AUTO_INCREMENT,
    origin_country TEXT,
    PRIMARY KEY (origin_id)
);

INSERT INTO origins (origin_country)
SELECT DISTINCT TRIM(`Country of Bean Origin`)
FROM cacao_data
ORDER BY 1;

-- 3. Bars: one row per review, linked to companies and origins
CREATE TABLE bars (
    bar_id          INT NOT NULL AUTO_INCREMENT,
    company_id      INT NOT NULL,
    origin_id       INT NOT NULL,
    bar_name        TEXT,
    review_year     INT,
    cocoa_percent   DECIMAL(5,2),
    ingredients     TEXT,
    characteristics TEXT,
    rating          DOUBLE,
    PRIMARY KEY (bar_id),
    FOREIGN KEY (company_id) REFERENCES companies (company_id),
    FOREIGN KEY (origin_id)  REFERENCES origins (origin_id)
);

INSERT INTO bars (company_id, origin_id, bar_name, review_year,
                  cocoa_percent, ingredients, characteristics, rating)
SELECT c.company_id,
       o.origin_id,
       TRIM(d.`Specific Bean Origin or Bar Name`),
       d.`Review Date`,
       CAST(REPLACE(d.`Cocoa Percent`, '%', '') AS DECIMAL(5,2)),   -- '70%' -> 70.00
       TRIM(d.`Ingredients`),
       TRIM(d.`Most Memorable Characteristics`),
       d.`Rating`
FROM cacao_data AS d
JOIN companies  AS c ON c.company_name     = TRIM(d.`Company (Manufacturer)`)
                    AND c.company_location = TRIM(d.`Company Location`)
JOIN origins    AS o ON o.origin_country   = TRIM(d.`Country of Bean Origin`);

-- 4. Checks
SELECT COUNT(*) FROM cacao_data;   -- rows imported
SELECT COUNT(*) FROM bars;         -- should be the same number
SELECT COUNT(*) FROM companies;
SELECT COUNT(*) FROM origins;
