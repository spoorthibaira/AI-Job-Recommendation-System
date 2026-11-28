
import sqlite3

DATABASE = "/tmp/jobs.db"
def connect_db():
    return sqlite3.connect(DATABASE)


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT NOT NULL,
            skills TEXT NOT NULL,
            description TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS search_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            skills TEXT NOT NULL,
            searched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM jobs")

    if cursor.fetchone()[0] == 0:
        sample_jobs = [
            ("Python Developer", "Tech Solutions", "Hyderabad",
             "Python, Flask, SQL", "Develop Python applications."),
            ("Web Developer", "Creative Labs", "Chennai",
             "HTML, CSS, JavaScript", "Build responsive websites."),
            ("Data Analyst", "DataWorks", "Bangalore",
             "Python, SQL, Excel", "Analyze data and create reports."),
            ("Java Developer", "Code Systems", "Hyderabad",
             "Java, Spring Boot, SQL", "Develop backend applications."),
            ("Machine Learning Engineer", "AI Innovations", "Remote",
             "Python, Machine Learning, SQL", "Build machine learning models.")
        ]

        cursor.executemany("""
            INSERT INTO jobs (title, company, location, skills, description)
            VALUES (?, ?, ?, ?, ?)
        """, sample_jobs)

    conn.commit()
    conn.close()


def get_all_jobs():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM jobs")
    jobs = cursor.fetchall()

    conn.close()
    return jobs


def save_search(skills):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO search_history (skills) VALUES (?)",
        (skills,)
    )

    conn.commit()
    conn.close()


def get_search_history():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT skills, searched_at
        FROM search_history
        ORDER BY id DESC
        LIMIT 5
    """)

    history = cursor.fetchall()
    conn.close()

    return history
