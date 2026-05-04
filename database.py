import sqlite3

def create_database():
    # Connect to (or create) the database file
    connection = sqlite3.connect('madridista.db')
    cursor = connection.cursor()

    # Create a table for team information
    # Using IF NOT EXISTS prevents errors if the table is already there
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS teams (
            team_id INTEGER PRIMARY KEY,
            name TEXT,
            founded INTEGER,
            venue_name TEXT,
            venue_capacity INTEGER,
            logo_url TEXT
        )
    ''')

    connection.commit()
    connection.close()
    print("Database and 'teams' table are ready!")

if __name__ == "__main__":
    create_database()