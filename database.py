import sqlite3
import os

DB_PATH = 'database.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    # Create users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')
    # Create user history table
    c.execute('''
        CREATE TABLE IF NOT EXISTS recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            qualifications TEXT,
            skills TEXT,
            certifications TEXT,
            interests TEXT,
            languages TEXT,
            subjects TEXT,
            recommended_skill TEXT,
            recommended_project TEXT,
            explanation TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    conn.commit()
    conn.close()

def create_user(username, password_hash):
    conn = get_db_connection()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def get_user_by_username(username):
    conn = get_db_connection()
    user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    conn.close()
    return user

def update_password(username, new_password_hash):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute("UPDATE users SET password_hash = ? WHERE username = ?", (new_password_hash, username))
    conn.commit()
    affected = c.rowcount
    conn.close()
    return affected > 0

def save_recommendation(user_id, input_data, rec_data):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''
        INSERT INTO recommendations 
        (user_id, qualifications, skills, certifications, interests, languages, subjects, 
        recommended_skill, recommended_project, explanation) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        user_id, 
        input_data.get('qualifications', ''),
        input_data.get('skills', ''),
        input_data.get('certifications', ''),
        input_data.get('interests', ''),
        input_data.get('languages', ''),
        input_data.get('subjects', ''),
        rec_data.get('Recommended_Skill', ''),
        str(rec_data.get('Recommended_Project', '')),
        rec_data.get('Explanation', '')
    ))
    conn.commit()
    conn.close()

def get_user_history(user_id):
    conn = get_db_connection()
    history = conn.execute("SELECT * FROM recommendations WHERE user_id = ? ORDER BY timestamp DESC", (user_id,)).fetchall()
    conn.close()
    return history
