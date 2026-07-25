import os
import requests
from dotenv import load_dotenv

# Load environment variables from the .env file in the project root
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))


class FootballAPI:
    def __init__(self, api_key):
        self.headers = {'x-apisports-key': api_key}
        self.base_url = "https://v3.football.api-sports.io"

    def fetch_team_info(self, team_id):
        url = f"{self.base_url}/teams"
        params = {"id": team_id}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            return data.get('response', [None])[0]
        except Exception:
            return None

    def fetch_squad(self, team_id):
        url = f"{self.base_url}/players/squads"
        params = {"team": team_id}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            return data.get('response', [{}])[0].get('players', [])
        except Exception:
            return []

    def fetch_fixtures(self, team_id, season=2024):
        url = f"{self.base_url}/fixtures"
        params = {"team": team_id, "season": season}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            return data.get('response', [])
        except Exception:
            return []


# Global instance used across the app (same pattern as `db` in database.py)
api_client = FootballAPI(os.getenv("FOOTBALL_API_KEY"))