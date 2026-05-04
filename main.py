import os
import requests
import sqlite3
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("FOOTBALL_API_KEY")

def save_team_to_db(team_data):
    """Saves the team and venue information into the local SQLite database."""
    conn = sqlite3.connect('madridista.db')
    cursor = conn.cursor()
    
    # Extracting data from the API response structure
    team = team_data['team']
    venue = team_data['venue']
    
    # INSERT OR REPLACE handles updates if the team already exists
    cursor.execute('''
        INSERT OR REPLACE INTO teams (team_id, name, founded, venue_name, venue_capacity, logo_url)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (team['id'], team['name'], team['founded'], venue['name'], venue['capacity'], team['logo']))
    
    conn.commit()
    conn.close()
    print(f"Successfully saved {team['name']} to the local database!")

def fetch_real_madrid_data():
    """Fetches Real Madrid data from the API and triggers the save function."""
    url = "https://v3.football.api-sports.io/teams"
    headers = {"x-apisports-key": API_KEY}
    params = {"id": "541"} # Real Madrid's Unique ID

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()

        if data.get('response'):
            team_info = data['response'][0]
            save_team_to_db(team_info)
        else:
            print("No data found. Check your API key or parameters.")
            
    except Exception as e:
        print(f"An error occurred during API fetch: {e}")

if __name__ == "__main__":
    fetch_real_madrid_data()