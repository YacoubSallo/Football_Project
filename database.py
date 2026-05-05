import sqlite3

class DatabaseManager:
    def __init__(self, db_name='madridista.db'):
        self.db_name = db_name
        self._create_tables()

    def _get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn

    def _create_tables(self):
        """Initializes the database schema."""
        with self._get_connection() as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS teams (
                    team_id INTEGER PRIMARY KEY,
                    name TEXT,
                    founded INTEGER,
                    venue_name TEXT,
                    venue_capacity INTEGER,
                    logo_url TEXT
                )
            ''')

            conn.execute('''
                CREATE TABLE IF NOT EXISTS players (
                    player_id INTEGER PRIMARY KEY,
                    team_id INTEGER,
                    name TEXT,
                    age INTEGER,
                    number INTEGER,
                    position TEXT,
                    photo_url TEXT,
                    FOREIGN KEY (team_id) REFERENCES teams (team_id)
                )
            ''')

            conn.commit()

    def get_team(self, team_id):
        """Fetches a team from the database by ID."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM teams WHERE team_id = ?", (team_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def save_team(self, team_data):
        """Saves or updates team information."""
        team = team_data['team']
        venue = team_data['venue']
        
        with self._get_connection() as conn:
            conn.execute('''
                INSERT OR REPLACE INTO teams (team_id, name, founded, venue_name, venue_capacity, logo_url)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (team['id'], team['name'], team['founded'], venue['name'], venue['capacity'], team['logo']))
            conn.commit()

    def save_player(self, team_id, p):
        """Saves a player to the database."""
        with self._get_connection() as conn:
            conn.execute('''
                INSERT OR REPLACE INTO players (player_id, team_id, name, age, number, position, photo_url)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (p['id'], team_id, p['name'], p['age'], 
                  p['number'], p['position'], p['photo']))
            conn.commit()

    def get_squad(self, team_id):
        """Gets the whole squad for a team sorted by position and number."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            query = '''
                SELECT * FROM players 
                WHERE team_id = ? 
                ORDER BY 
                    CASE position
                        WHEN 'Goalkeeper' THEN 1
                        WHEN 'Defender' THEN 2
                        WHEN 'Midfielder' THEN 3
                        WHEN 'Attacker' THEN 4
                        ELSE 5
                    END,
                    number ASC
            '''
            cursor.execute(query, (team_id,))
            return [dict(row) for row in cursor.fetchall()]