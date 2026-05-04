import os
import requests
import sqlite3
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("FOOTBALL_API_KEY")

def get_team_from_db(team_id):
    """Checks if the team exists in the local database."""
    conn = sqlite3.connect('madridista.db')
    # This row_factory makes the result act like a dictionary
    conn.row_factory = sqlite3.Row 
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM teams WHERE team_id = ?", (team_id,))
    row = cursor.fetchone()
    conn.close()
    
    return row # Returns None if not found, or the data if found

def save_team_to_db(team_data):
    """Saves API data to the local database."""
    conn = sqlite3.connect('madridista.db')
    cursor = conn.cursor()
    
    team = team_data['team']
    venue = team_data['venue']
    
    cursor.execute('''
        INSERT OR REPLACE INTO teams (team_id, name, founded, venue_name, venue_capacity, logo_url)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (team['id'], team['name'], team['founded'], venue['name'], venue['capacity'], team['logo']))
    
    conn.commit()
    conn.close()

def fetch_from_api(team_id):
    """Fetches data from the API as a fallback."""
    print(f"--- Calling API for team ID {team_id} ---")
    url = "https://v3.football.api-sports.io/teams"
    headers = {"x-apisports-key": API_KEY}
    params = {"id": team_id}

    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    if data.get('response'):
        team_info = data['response'][0]
        save_team_to_db(team_info)
        return team_info
    return None

def get_team_data(team_id):
    """The 'Smart' function: Database first, then API."""
    # 1. Try to get data from local database
    local_data = get_team_from_db(team_id)
    
    if local_data:
        print(f"--- Found {local_data['name']} in local database! (Saving API credits) ---")
        return dict(local_data) # Convert SQLite row to normal dictionary
    
    # 2. If not in DB, call the API
    return fetch_from_api(team_id)

if __name__ == "__main__":
    # Test with Real Madrid (541)
    team = get_team_data(541)
    
    if team:
        # Note: API uses 'team'->'name', DB uses 'name' directly. 
        # This is a small difference we handle here.
        name = team.get('name') or team['team']['name']
        print(f"Ready to work with: {name}")