# 🍫 The Best of the Best
## Choosing premium chocolate for corporate gifts with 2,584 expert reviews

*SQL mini project · Anastasiia · Ana · Sandra · Maisa*

**Presentation:** [The Best of the Best - Premium Chocolate for Corporate Gifts](https://docs.google.com/presentation/d/14xngtWt9jEgZj7DG40bfxm61csQLDD5XD_bVfhwKCWk/edit?usp=sharing)

![65–75% cocoa is most often premium](images/cocoa_bands.png)

---

## 1. The business question

We are a **corporate gifting company**. Our clients give chocolate to their partners, so it has to be the best.

> **Which makers, and which cocoa percentage and recipe, are reliably premium?**

- **Our definition of premium:** a rating of **3.5 or higher** on the 1–5 scale, the reviewer's own "Highly Recommended" level.
- **H1 · Recipe:** pure recipes (beans, sugar, cocoa butter) score higher than bars with lecithin or vanilla.
- **H2 · Cocoa %:** around 70% cocoa scores better than very dark bars (over 85%).

## 2. The data

| 2,584 | 598 | 63 | 39% |
|---|---|---|---|
| bars reviewed | chocolate makers | bean-origin countries | of bars are premium (3.5+) |

- **Source:** [Flavors of Cacao](http://flavorsofcacao.com/chocolate_database.html) ratings (Kaggle, 2022 version), with reviews from 2006 to 2022.
- **One row = one bar:** maker, maker's country, bean origin, cocoa %, ingredients, tasting notes and a rating from 1 to 5.
- **Ingredient codes:** B = beans, S = sugar, S\* = other sweetener, C = cocoa butter, V = vanilla, L = lecithin, Sa = salt.

## 3. Our process

| 1 · Explore (easy) | 2 · Design (hard) | 3 · Import (hardest) | 4 · Solution |
|---|---|---|---|
| Reading and checking the raw CSV in Python went smoothly. | The ERD meant lots of new concepts: keys, cardinality, bridge tables. We tried several designs. | The long way (split CSVs, scripts, wizards) kept failing: wrong types, Excel decimals, lost rows. | Upload the file to MySQL as it is, then build the tables with SQL. |

We planned six tables and delivered **three that work, with 2,584 of 2,588 rows**.

### Database design: one flat file became three related tables

![ERD](images/erd.png)

Each maker and each origin country is stored once. A bar points to its maker and to its origin with a foreign key.

## 4. Insights

| | Insight | SQL used |
|---|---|---|
| **1 · Makers** | A small group of makers is consistently excellent. **96 makers** with 5+ bars beat the average of 3.20. **Soma** keeps a 3.60 average across **57 bars**, which makes it the most reliable supplier. | JOIN · GROUP BY · HAVING · subquery |
| **2 · Bean origins** | **The maker matters more than the origin.** The best origin (Solomon Islands) is premium 50% of the time, the average is 39%, and Soma reaches 75%. | JOIN · GROUP BY · HAVING COUNT(\*) ≥ 10 |
| **3 · Cocoa % (H2 confirmed)** | **65–75% cocoa** is premium 42% of the time, against 9% for bars over 85%. | CASE · GROUP BY · AVG(rating ≥ 3.5) |
| **4 · Recipe (H1 confirmed)** | **Pure recipes** are premium 42% of the time, against 33% for bars with lecithin or vanilla, a gap of 9 points. | CASE with LIKE · GROUP BY |

![Average rating per bean origin](images/bean_origin_map.png)

![The maker matters more than the origin](images/origin_vs_maker.png)

## 5. Recommendation: buy top-rated bars made from pure, quality beans

1. **Good rating:** rated 3.5+ by a proven maker (5+ bars and an above-average score), such as Soma.
2. **Quality beans:** 65–75% cocoa and nothing added (only beans, sugar and cocoa butter).

**119 bars reviewed since 2018 pass both rules.** Examples, all rated 4.0: Soma (Uganda, 70%), Castronovo (Peru, 70%), Dandelion (Brazil, 70%), Dick Taylor (Mexico, 72%), Fresco (Venezuela, 68%).

## 6. Limitations

- One expert reviewer, so the ratings show expert taste, not the taste of gift recipients.
- No prices or availability.
- Dark chocolate only.
- 4 of the 2,588 rows were lost when the CSV was imported into MySQL (rows with quotation marks in the text).
- Some makers and origins have only a few bars (5–15), so their averages are less reliable.

## 7. Challenge, learnings and next steps

- **Our challenge:** limited time and experience. We planned six tables and delivered three that work.
- **What we learned:** design the tables first, check every import with `COUNT(*)`, and keep the raw file untouched.
- **Next steps:** add prices and availability, an ingredients bridge table, and a second reviewer's ratings.

## 8. Repository structure

```
Chocolate/
├── README.md
├── requirements.txt
├── run_pipeline.py                    ← runs the Python steps (explore + check the raw data)
├── data/
│   ├── raw/cacao2.csv                 ← original dataset (never changed)
│   ├── clean/cacao_clean.csv          ← tidy copy made by src/cleaning.py
│   └── results/                       ← one CSV per SQL query, exported from MySQL Workbench
├── sql/
│   ├── chocolate_cacao.sql            ← exported database (final schema + data)
│   ├── 01_build_relational_tables.sql ← builds the 3 tables from the imported file
│   └── queries.sql                    ← all analysis queries
├── src/                               ← Python code, written as functions
│   ├── config.py                      ← folder paths, the 3.5 premium rule, our colours
│   ├── acquisition.py                 ← load and profile the raw CSV
│   ├── cleaning.py                    ← tidy the data and run quality checks
│   ├── analysis.py                    ← read the SQL results, prepare them for charts
│   └── visualization.py               ← chart functions (matplotlib + Plotly map)
├── notebooks/
│   ├── chocolate_report.ipynb         ← 📖 the full report
│   └── bean_origin_map.ipynb          ← world maps of the bean origins (Plotly)
└── images/                            ← ERD, map and charts
```

**Pipeline:** acquisition (Python: `acquisition.py`) → transformation (Python checks in `cleaning.py`, tables built in SQL) → loading (MySQL import + `01_build_relational_tables.sql`) → analysis (`queries.sql`) → reporting (notebook).

The report notebook only loads results and calls functions from `src/`. All cleaning and processing code is kept outside the notebook.

## 9. How to reproduce

You need Python 3.10+ and MySQL 8 (MySQL Workbench).

1. **Get the files:** `git clone https://github.com/sandraicgoncalves-cyber/Chocolate.git`, then `pip install -r requirements.txt`.
2. **Create the database:** in MySQL Workbench, create a schema called `cacao`, then use *Server ▸ Data Import ▸ Import from Self-Contained File* with `sql/chocolate_cacao.sql`.
3. **Run the queries:** open `sql/queries.sql` in Workbench and run it.
4. **Read the report:** open `notebooks/chocolate_report.ipynb` in Jupyter. It reads the saved query results from `data/results/`, so it works without MySQL. Run all cells to see the interactive Plotly map (GitHub shows the static picture of it).

## 10. Tools

Python (pandas, matplotlib, Plotly) · MySQL 8 · MySQL Workbench · Jupyter Notebook · GitHub
