import csv
import sqlite3
from contextlib import closing



def create_db(db_name):
    with closing(sqlite3.connect(db_name + '.db')) as conn:
        print('Database created.')
        c = conn.cursor()

        c.execute('''
            CREATE TABLE IF NOT EXISTS races (
                raceId INTEGER PRIMARY KEY,
                year INTEGER,
                round INTEGER,
                circuitId INTEGER,
                name TEXT,
                date DATE,
                time TIME,
                url TEXT,
                fp1_date DATE,
                fp1_time TIME,
                fp2_date DATE,
                fp2_time TIME,
                fp3_date DATE,
                fp3_time TIME,
                quali_date DATE,
                quali_time TIME,
                sprint_date DATE,
                sprint_time TIME,
                FOREIGN KEY (circuitId) REFERENCES circuits(circuitId)
            )
        ''')

        c.execute('''
            CREATE TABLE IF NOT EXISTS constructors (
                constructorId INTEGER PRIMARY KEY,
                constructorRef TEXT,
                name TEXT,
                nationality TEXT,
                url TEXT
            )
        ''')

        c.execute('''
            CREATE TABLE IF NOT EXISTS drivers (
                driverId INTEGER PRIMARY KEY,
                driverRef TEXT,
                number INTEGER,
                code TEXT,
                forename TEXT,
                surname TEXT,
                dob DATE,
                nationality TEXT,
                url TEXT
            )
        ''')

        c.execute('''
            CREATE TABLE IF NOT EXISTS results (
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
                rank INTEGER,
                fastestLapTime TIME,
                fastestLapSpeed TEXT,
                statusId TEXT,
                FOREIGN KEY (raceId) REFERENCES races(raceId),
                FOREIGN KEY (driverId) REFERENCES drivers(driverId),
                FOREIGN KEY (constructorId) REFERENCES constructors(constructorId)
            )
        ''')

        c.execute('''
            CREATE TABLE IF NOT EXISTS circuits (
                circuitId INTEGER PRIMARY KEY,
                circuitRef TEXT,
                name TEXT,
                location TEXT,
                country TEXT,
                lat REAL,
                lng REAL,
                alt REAL,
                url TEXT
            )
        ''')

        c.execute('''
            CREATE TABLE IF NOT EXISTS lapTimes (
                lapTimeId INTEGER PRIMARY KEY,
                raceId INTEGER,
                driverId INTEGER,
                lap INTEGER,
                position INTEGER,
                time TEXT,
                milliseconds INTEGER,
                FOREIGN KEY (raceId) REFERENCES races(raceId),
                FOREIGN KEY (driverId) REFERENCES drivers(driverId)
            )
        ''')

        c.execute('''
            CREATE TABLE IF NOT EXISTS pitStops (
                raceId INTEGER,
                driverId INTEGER,
                stop INTEGER,
                lap INTEGER,
                time TEXT,
                duration DECIMAL(4,4),
                milliseconds INTEGER,
                FOREIGN KEY (raceId) REFERENCES races(raceId),
                FOREIGN KEY (driverId) REFERENCES drivers(driverId)
            )
        ''')

        conn.commit()
        print('Tables created.')

def populate_from_csv(db_name, csv_files):
    with closing(sqlite3.connect(db_name + '.db')) as conn:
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
