# Formula 1 analytics with Python and SQLite

This project turns 14 Formula 1 CSV files into a local SQLite database and uses SQL, pandas, Matplotlib and Seaborn to explore the racing calendar, circuits, constructors and lap times.

The included snapshot covers **1,101 races from 1950 to 2023**, 77 circuits, 858 drivers and 26,280 race result rows. The calendar reached 22 races in each of 2021, 2022 and 2023. The United States has the most circuits in the snapshot, with 11.

## Run the notebook

From the repository root, install the dependencies and launch JupyterLab.

```bash
python -m pip install -r requirements.txt
python -m jupyterlab
```

Open [Main.ipynb](Main.ipynb) and run the cells in order in a fresh working directory. The notebook creates `F1 Results.db` and inserts the rows from [data](data/). Reuse the database for subsequent queries by running only the analysis and plotting cells. Repeating the import against an existing database can violate primary keys.

## Project structure

| File | Purpose |
| --- | --- |
| [F1DB.py](F1DB.py) | Core tables for races, drivers, constructors, results, circuits, lap times and pit stops |
| [QueryF1DB.py](QueryF1DB.py) | Seven additional tables, CSV loading and the five analytical queries |
| [VisQueryF1DB.py](VisQueryF1DB.py) | Bar, line and pie charts built from query results |

## Questions explored

1. How many circuits are listed in each country?
2. How has the number of races changed by season?
3. How are constructors distributed by nationality?
4. How do cumulative points and race counts compare for constructors with more than 100 points?
5. How have the fastest recorded laps changed across the five circuits with the most years of lap data?

The fastest-lap query converts minute-and-second strings to seconds before taking the minimum for each circuit and year. Missing times are excluded. The result spans 383 circuit-year combinations starting in 2004. Different track layouts and regulations can affect comparisons.

The data files use the Ergast Formula 1 dataset structure. The analysis reflects the bundled snapshot.

Completed for Business Computing, 2023–24.
