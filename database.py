import sqlite3
from datetime import datetime


# Initialize Database
def initialize_db():
    conn = sqlite3.connect("phishguard.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            result TEXT,
            confidence REAL,
            scan_time TEXT
        )
    """)

    conn.commit()
    conn.close()


# Save Scan Result
def save_scan(url, result, confidence):
    conn = sqlite3.connect("phishguard.db")
    cursor = conn.cursor()

    scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO scan_history (url, result, confidence, scan_time)
        VALUES (?, ?, ?, ?)
    """, (url, result, confidence, scan_time))

    conn.commit()
    conn.close()


# Get Scan History
def get_scan_history():
    conn = sqlite3.connect("phishguard.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT url, result, confidence, scan_time
        FROM scan_history
        ORDER BY id DESC
    """)

    history = cursor.fetchall()
    conn.close()

    return history


# Get Dashboard Statistics
def get_stats():
    conn = sqlite3.connect("phishguard.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM scan_history")
    total_scans = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM scan_history
        WHERE result = 'Phishing URL'
    """)
    phishing_count = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*) FROM scan_history
        WHERE result = 'Benign URL'
    """)
    benign_count = cursor.fetchone()[0]

    conn.close()

    return total_scans, phishing_count, benign_count

