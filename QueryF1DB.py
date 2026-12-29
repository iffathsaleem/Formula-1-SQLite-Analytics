import sqlite3
from contextlib import closing
import pandas as pd
import csv



def connect_to_db():
    return sqlite3.connect('F1 Results.db')

def create_tables():
    conn = connect_to_db()
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS sprint_results (
            resultId INTEGER PRIMARY KEY,
            raceId INTEGER,
            driverId INTEGER,
            constructorId INTEGER,
            number INTEGER,
            grid INTEGER,
            position INTEGER,
            positionText TEXT,
            positionOrder INTEGER,
            points REAL,
            laps INTEGER,
            time TEXT,
            milliseconds INTEGER,
            fastestLap INTEGER,
            fastestLapTime TIME,
            statusId TEXT,
            FOREIGN KEY (raceId) REFERENCES races(raceId),
            FOREIGN KEY (driverId) REFERENCES drivers(driverId),
            FOREIGN KEY (constructorId) REFERENCES constructors(constructorId)
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS constructor_standings (
            constructorStandingsId INTEGER PRIMARY KEY,
            raceId INTEGER,
            constructorId INTEGER,
            points REAL,
            position INTEGER,
            positionText TEXT,
            wins INTEGER,
            FOREIGN KEY (raceId) REFERENCES races(raceId),
            FOREIGN KEY (constructorId) REFERENCES constructors(constructorId)
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS qualifying (
            qualifyId INTEGER PRIMARY KEY,
            raceId INTEGER,
            driverId INTEGER,
            constructorId INTEGER,
            number INTEGER,
            position INTEGER,
            q1 TEXT,
            q2 TEXT,
            q3 TEXT,
            FOREIGN KEY (raceId) REFERENCES races(raceId),
            FOREIGN KEY (driverId) REFERENCES drivers(driverId),
            FOREIGN KEY (constructorId) REFERENCES constructors(constructorId)
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS driver_standings (
            driverStandingsId INTEGER PRIMARY KEY,
            raceId INTEGER,
            driverId INTEGER,
            points REAL,
            position INTEGER,
            positionText TEXT,
            wins INTEGER,
            FOREIGN KEY (raceId) REFERENCES races(raceId),
            FOREIGN KEY (driverId) REFERENCES drivers(driverId)
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS status (
            statusId TEXT PRIMARY KEY,
            status TEXT
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS seasons (
            year INTEGER PRIMARY KEY,
            url TEXT
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS constructor_results (
            constructorResultsId INTEGER PRIMARY KEY,
            raceId INTEGER,
            constructorId INTEGER,
            points REAL,
            status TEXT,
            FOREIGN KEY (raceId) REFERENCES races(raceId),
            FOREIGN KEY (constructorId) REFERENCES constructors(constructorId)
        )
    ''')
    conn.commit()
    print('Tables created.')
    conn.close()

def populate_from_csv(db_name, csv_files):
    conn = sqlite3.connect(db_name + '.db')
    c = conn.cursor()

    try:
        for table, file in csv_files.items():
            with open(file, 'r', encoding='utf-8') as csv_file:
                reader = csv.DictReader(csv_file)

                for row in reader:
                    columns = ', '.join(row.keys())
                    placeholders = ', '.join(':' + key for key in row.keys())
                    query = f'INSERT INTO {table} ({columns}) VALUES ({placeholders})'
                    c.execute(query, row)

        conn.commit()
        print('Data entered.')

    finally:
        conn.close()

def circuits_per_country():
    with closing(connect_to_db()) as conn:
        query = '''
            SELECT country, COUNT(DISTINCT circuitId) AS num_circuits
            FROM circuits
            GROUP BY country
        '''
        df = pd.read_sql_query(query, conn)

    return df

def races_per_season():
    with closing(connect_to_db()) as conn:
        query = '''
            SELECT year, COUNT(DISTINCT raceId) AS num_races
            FROM races
            GROUP BY year
        '''
        df = pd.read_sql_query(query, conn)

    return df

def constructors_per_nationality():
    with closing(connect_to_db()) as conn:
        query = '''
            SELECT nationality, COUNT(DISTINCT constructorId) AS num_constructors
            FROM constructors
            GROUP BY nationality
        '''
        df = pd.read_sql_query(query, conn)

    return df

def points_and_races_per_constructor():
    with closing(connect_to_db()) as conn:
        query = '''
            SELECT constructors.name, COUNT(DISTINCT results.raceId) AS num_races,
            SUM(results.points) AS total_points
            FROM constructors
            LEFT JOIN results ON constructors.constructorId = results.constructorId
            GROUP BY constructors.name
            HAVING num_races > 0 AND total_points > 0
        '''
        df = pd.read_sql_query(query, conn)

    return df

def fastest_lap_trend():
    with closing(connect_to_db()) as conn:
        query = '''
            SELECT races.year, circuits.name AS circuit, MIN(
                CAST(substr(results.fastestLapTime, 1, instr(results.fastestLapTime, ':') - 1) AS REAL) * 60
                + CAST(substr(results.fastestLapTime, instr(results.fastestLapTime, ':') + 1) AS REAL)
            ) AS fastest_lap_time
            FROM races
            JOIN circuits ON races.circuitId = circuits.circuitId
            JOIN results ON races.raceId = results.raceId
            WHERE results.fastestLapTime IS NOT NULL AND results.fastestLapTime <> '\\N'
            GROUP BY races.year, circuits.name
            ORDER BY races.year, circuits.name
        '''
        df = pd.read_sql_query(query, conn)

    return df
