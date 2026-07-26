import sqlite3
import os

class DatabaseManager:
    def __init__(self, db_name='database.db'):
        # Ensure the database file is always resolved relative to this file's location,
        # regardless of the current working directory the app is run from
        self.db_name = os.path.join(os.path.dirname(__file__), db_name)
        self._create_tables()

    def _get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn

    def _create_tables(self):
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
            conn.execute('''
                CREATE TABLE IF NOT EXISTS fixtures (
                    fixture_id INTEGER PRIMARY KEY,
                    team_id INTEGER,
                    league_name TEXT,
                    date TEXT,
                    home_team TEXT,
                    away_team TEXT,
                    home_goals INTEGER,
                    away_goals INTEGER,
                    status TEXT,
                    FOREIGN KEY (team_id) REFERENCES teams (team_id)
                )
            ''')
            conn.commit()


    def get_team(self, team_id):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM teams WHERE team_id = ?", (team_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_all_teams(self):
        """Fetches all teams stored in the database."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM teams")
            rows = cursor.fetchall()
            return [dict(row) for row in rows]

    def save_team(self, team_data):
        team = team_data['team']
        venue = team_data['venue']
        with self._get_connection() as conn:
            conn.execute('''
                INSERT OR REPLACE INTO teams (team_id, name, founded, venue_name, venue_capacity, logo_url)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (team['id'], team['name'], team['founded'], venue['name'], venue['capacity'], team['logo']))
            conn.commit()


    def get_squad(self, team_id):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            query = '''
                SELECT * FROM players WHERE team_id = ? 
                ORDER BY CASE position
                    WHEN 'Goalkeeper' THEN 1 WHEN 'Defender' THEN 2
                    WHEN 'Midfielder' THEN 3 WHEN 'Attacker' THEN 4 ELSE 5 END,
                number ASC
            '''
            cursor.execute(query, (team_id,))
            return [dict(row) for row in cursor.fetchall()]
        

    def save_squad(self, team_id, squad_data):
        """Saves a list of players to the database."""
        for player in squad_data:
            self.save_player(team_id, player)


    def get_player(self, player_id):
        """Fetches a specific player by ID from the database."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM players WHERE player_id = ?", (player_id,))
            row = cursor.fetchone()
            return dict(row) if row else None


    def get_all_players(self):
        """Fetches all players stored in the database (across all teams), for the search bar."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM players")
            rows = cursor.fetchall()
            return [dict(row) for row in rows]


    def save_player(self, team_id, p):
        with self._get_connection() as conn:
            conn.execute('''
                INSERT OR REPLACE INTO players (player_id, team_id, name, age, number, position, photo_url)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (p['id'], team_id, p['name'], p['age'], p['number'], p['position'], p['photo']))
            conn.commit()


    def get_fixtures(self, team_id):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM fixtures WHERE team_id = ? ORDER BY date ASC", (team_id,))
            return [dict(row) for row in cursor.fetchall()]
        

    def save_fixture(self, team_id, f):
        home_goals = f.get('goals', {}).get('home')
        away_goals = f.get('goals', {}).get('away')
        with self._get_connection() as conn:
            conn.execute('''
                INSERT OR REPLACE INTO fixtures 
                (fixture_id, team_id, league_name, date, home_team, away_team, home_goals, away_goals, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (f['fixture']['id'], team_id, f['league']['name'], f['fixture']['date'],
                  f['teams']['home']['name'], f['teams']['away']['name'],
                  home_goals, away_goals, f['fixture']['status']['short']))
            conn.commit()

db = DatabaseManager()