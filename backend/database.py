import sqlite3
import os
import json

class DatabaseManager:
    def __init__(self, db_name='database.db'):
        self.db_name = os.path.join(os.path.dirname(__file__), db_name)
        self._create_tables()
        self._migrate_players_table()
        self._migrate_fixtures_table()
        self._migrate_teams_table()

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
                    home_logo TEXT,
                    away_logo TEXT,
                    FOREIGN KEY (team_id) REFERENCES teams (team_id)
                )
            ''')
            conn.execute('''
                CREATE TABLE IF NOT EXISTS league_standings (
                    league_id INTEGER,
                    season INTEGER,
                    standings_data TEXT,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (league_id, season)
                )
            ''')
            conn.execute('''
                CREATE TABLE IF NOT EXISTS leagues (
                    league_id INTEGER PRIMARY KEY,
                    name TEXT,
                    country TEXT,
                    logo_url TEXT,
                    type TEXT
                )
            ''')
            conn.execute('''
                CREATE TABLE IF NOT EXISTS league_player_stats (
                    league_id INTEGER,
                    season INTEGER,
                    stats_data TEXT,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (league_id, season)
                )
            ''')
            conn.commit()

    def _migrate_players_table(self):
        """Adds new detail columns to the players table if they don't already exist.
        Needed because CREATE TABLE IF NOT EXISTS won't add columns to a table
        that was already created in a previous run."""
        new_columns = {
            "nationality": "TEXT",
            "height": "TEXT",
            "weight": "TEXT",
            "injured": "INTEGER",
            "season_stats": "TEXT"
        }
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(players)")
            existing_columns = [row["name"] for row in cursor.fetchall()]

            for column_name, column_type in new_columns.items():
                if column_name not in existing_columns:
                    conn.execute(f"ALTER TABLE players ADD COLUMN {column_name} {column_type}")
            conn.commit()

    def _migrate_fixtures_table(self):
        """Adds logo columns to the fixtures table if it already exists without losing old data."""
        new_columns = {
            "home_logo": "TEXT",
            "away_logo": "TEXT"
        }
        
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(fixtures)")
            existing_columns = [row["name"] for row in cursor.fetchall()]

            for column_name, column_type in new_columns.items():
                if column_name not in existing_columns:
                    conn.execute(f"ALTER TABLE fixtures ADD COLUMN {column_name} {column_type}")
            
            conn.commit()

    def _migrate_teams_table(self):
        """Adds league_id (which domestic league a club plays in) and national
        (whether this 'team' is actually a national team, e.g. Brazil, France)
        to the teams table without losing existing data."""
        new_columns = {
            "league_id": "INTEGER",
            "national": "INTEGER"
        }
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(teams)")
            existing_columns = [row["name"] for row in cursor.fetchall()]

            for column_name, column_type in new_columns.items():
                if column_name not in existing_columns:
                    conn.execute(f"ALTER TABLE teams ADD COLUMN {column_name} {column_type}")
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

    def get_teams_by_league(self, league_id):
        """Fetches all teams saved under a specific league, for the League page."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM teams WHERE league_id = ?", (league_id,))
            return [dict(row) for row in cursor.fetchall()]

    def save_team(self, team_data, league_id=None):
        team = team_data['team']
        venue = team_data['venue']
        # National teams don't belong to a single domestic league the way clubs
        # do (they instead enter tournaments like the World Cup or Euros), so we
        # deliberately leave league_id as None for them rather than overloading
        # the field with a tournament ID.
        is_national = int(team.get('national', False))

        with self._get_connection() as conn:
            if league_id is None and not is_national:
                cursor = conn.cursor()
                cursor.execute("SELECT league_id FROM teams WHERE team_id = ?", (team['id'],))
                existing = cursor.fetchone()
                if existing:
                    league_id = existing['league_id']

            conn.execute('''
                INSERT OR REPLACE INTO teams (team_id, name, founded, venue_name, venue_capacity, logo_url, league_id, national)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (team['id'], team['name'], team['founded'], venue['name'], venue['capacity'], team['logo'], league_id, is_national))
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
            if not row:
                return None
            player_dict = dict(row)
            if player_dict.get("season_stats"):
                player_dict["season_stats"] = json.loads(player_dict["season_stats"])
            return player_dict


    def get_all_players(self):
        """Fetches all players stored in the database (across all teams), for the search bar."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM players")
            rows = cursor.fetchall()
            return [dict(row) for row in rows]


    def save_player(self, team_id, p):
        """Saves basic squad-level player info (name, age, number, position, photo)."""
        with self._get_connection() as conn:
            conn.execute('''
                INSERT OR REPLACE INTO players (player_id, team_id, name, age, number, position, photo_url)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (p['id'], team_id, p['name'], p['age'], p['number'], p['position'], p['photo']))
            conn.commit()


    def save_player_details(self, player_id, details):
        """Updates a player with the richer bio info AND aggregated season stats."""
        stats_json = json.dumps(details.get('season_stats')) if details.get('season_stats') else None
        with self._get_connection() as conn:
            conn.execute('''
                UPDATE players
                SET nationality = ?, height = ?, weight = ?, injured = ?, season_stats = ?
                WHERE player_id = ?
            ''', (details.get('nationality'), details.get('height'),
                  details.get('weight'), int(details.get('injured', False)),
                  stats_json, player_id))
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
                (fixture_id, team_id, league_name, date, home_team, away_team, home_goals, away_goals, status, home_logo, away_logo)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (f['fixture']['id'], team_id, f['league']['name'], f['fixture']['date'],
                  f['teams']['home']['name'], f['teams']['away']['name'],
                  home_goals, away_goals, f['fixture']['status']['short'],
                  f['teams']['home']['logo'], f['teams']['away']['logo'])) 
            conn.commit()


    def save_standings(self, league_id: int, season: int, standings_data: list):
        """Saves or updates the league table in the database."""
        standings_json = json.dumps(standings_data)
        
        with self._get_connection() as conn:
            conn.execute('''
                INSERT OR REPLACE INTO league_standings (league_id, season, standings_data, last_updated)
                VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            ''', (league_id, season, standings_json))
            conn.commit()

    def get_standings_by_team(self, team_id: int, season: int = 2024):
        """Loops through saved leagues to find if the team's table is already cached."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT standings_data FROM league_standings WHERE season = ?", (season,))
            rows = cursor.fetchall()
            
            for row in rows:
                if row['standings_data']:
                    league_data = json.loads(row['standings_data'])
                    
                    standings_lists = league_data.get('standings', [])
                    for group in standings_lists:
                        for rank in group:
                            if rank['team']['id'] == team_id:
                                return league_data
        return None

    def get_standings_by_league(self, league_id: int, season: int = 2024):
        """Directly fetches a cached standings table by league_id."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT standings_data FROM league_standings WHERE league_id = ? AND season = ?",
                (league_id, season)
            )
            row = cursor.fetchone()
            if row and row['standings_data']:
                return json.loads(row['standings_data'])
        return None


    def get_league(self, league_id):
        """Fetches basic info for a specific league from the database."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM leagues WHERE league_id = ?", (league_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_all_leagues(self):
        """Fetches all saved leagues, for the search bar."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM leagues")
            return [dict(row) for row in cursor.fetchall()]

    def save_league(self, league_data):
        """Saves basic league info (name, country, logo, type)."""
        league = league_data['league']
        country = league_data['country']
        with self._get_connection() as conn:
            conn.execute('''
                INSERT OR REPLACE INTO leagues (league_id, name, country, logo_url, type)
                VALUES (?, ?, ?, ?, ?)
            ''', (league['id'], league['name'], country['name'], league['logo'], league['type']))
            conn.commit()

    def save_player_stats(self, league_id: int, season: int, stats_data: list):
        """Saves or updates the formatted player stats (G+A) in the database."""
        stats_json = json.dumps(stats_data)
        
        with self._get_connection() as conn:
            conn.execute('''
                INSERT OR REPLACE INTO league_player_stats (league_id, season, stats_data, last_updated)
                VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            ''', (league_id, season, stats_json))
            conn.commit()

    def get_player_stats_by_league(self, league_id: int, season: int = 2024):
        """Fetches cached player stats (G+A) for a specific league."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT stats_data FROM league_player_stats WHERE league_id = ? AND season = ?",
                (league_id, season)
            )
            row = cursor.fetchone()
            
            # Return parsed JSON if data exists in cache
            if row and row['stats_data']:
                return json.loads(row['stats_data'])
                
        return None
        

db = DatabaseManager()