import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_name='redundancy.db'):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()
        print("✅ Connected to SQLite Database")

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS files (
                id INTEGER PRIMARY KEY,
                filename TEXT,
                filepath TEXT UNIQUE,
                file_size INTEGER,
                hash_value TEXT,
                date_added TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS duplicates (
                id INTEGER PRIMARY KEY,
                original_filepath TEXT,
                duplicate_filepath TEXT,
                hash_value TEXT,
                date_detected TEXT
            )
        ''')
        self.conn.commit()

    def add_file(self, filename, filepath, file_size, hash_value):
        cursor = self.conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO files (filename, filepath, file_size, hash_value, date_added)
                VALUES (?, ?, ?, ?, ?)
            ''', (filename, filepath, file_size, hash_value, datetime.now().isoformat()))
            self.conn.commit()
            return True
        except:
            return False

    def get_all_files(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM files")
        return cursor.fetchall()

    def close(self):
        self.conn.close()