import sqlite3

print("Building the database...")

# 1. Connect to the database (This creates the file if it doesn't exist!)
connection = sqlite3.connect("focus_data.db")

# 2. Create a 'cursor' - this is the tool we use to send commands to the database
cursor = connection.cursor()

# 3. Write our SQL command to create a table with specific columns
cursor.execute('''
    CREATE TABLE IF NOT EXISTS activity_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        window_title TEXT,
        time_spent_seconds INTEGER,
        log_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

# 4. Save (commit) the changes and close the connection
connection.commit()
connection.close()

print("Success! Database 'focus_data.db' is ready to go.")