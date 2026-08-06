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
        
    def fetch_league_teams(self, league_id, season=2024):
        # Fetch all teams for a specific league and season from API-Football
        url = f"{self.base_url}/teams"
        params = {"league": league_id, "season": season}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            return data.get('response', [])
        except Exception as e:
            print(f"Error fetching league: {e}")
            return []

    def fetch_player_info(self, player_id, season=2024):
        url = f"{self.base_url}/players"
        params = {"id": player_id, "season": season}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            return data.get('response', [None])[0]
        except Exception:
            return None

    def fetch_standings(self, league_id, season=2024):
        """Fetches the league standings for a specific league and season"""
        url = f"{self.base_url}/standings"
        params = {"league": league_id, "season": season}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            return data.get('response', [])
        except Exception as e:
            print(f"Error fetching standings: {e}")
            return []

    def fetch_standings_by_team(self, team_id, season=2024):
        """Fetches the league table automatically based on a team's ID."""
        url = f"{self.base_url}/standings"
        params = {"team": team_id, "season": season}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            return data.get('response', [])
        except Exception as e:
            print(f"Error fetching standings: {e}")
            return []

    def fetch_league_info(self, league_id):
        """Fetches basic metadata about a specific league (name, logo, country, type)."""
        url = f"{self.base_url}/leagues"
        params = {"id": league_id}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            return data.get('response', [None])[0]
        except Exception:
            return None

    def search_leagues(self, name):
        """Looks up leagues/tournaments by name (e.g. 'Copa America', 'AFCON'),
        so we can find the correct league_id to hardcode into a seed list,
        instead of guessing IDs and risking silent failures."""
        url = f"{self.base_url}/leagues"
        params = {"search": name}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            return data.get('response', [])
        except Exception as e:
            print(f"Error searching leagues: {e}")
            return []


    def format_player_stats(self, raw_data):
        # Array to hold all processed players
        all_players = []
        
        for item in raw_data:
            player = item.get("player", {})
            stats = item.get("statistics", [{}])[0]
            
            goals = stats.get("goals", {}).get("total") or 0
            assists = stats.get("goals", {}).get("assists") or 0
            g_a = goals + assists
            
            all_players.append({
                "player_id": player.get("id"),
                "name": player.get("name"),
                "photo": player.get("photo"),
                "team_name": stats.get("team", {}).get("name"),
                "team_logo": stats.get("team", {}).get("logo"),
                "goals": goals,
                "assists": assists,
                "g_a": g_a
            })
            
        # Sort and slice top 5 for each category
        # Sort by goals descending
        top_goals = sorted(all_players, key=lambda x: x["goals"], reverse=True)[:5]
        # Sort by assists descending
        top_assists = sorted(all_players, key=lambda x: x["assists"], reverse=True)[:5]
        # Sort by G+A descending
        top_ga = sorted(all_players, key=lambda x: x["g_a"], reverse=True)[:5]
        
        # Return as an object containing the three separate leaderboards
        return {
            "goals": top_goals,
            "assists": top_assists,
            "g_a": top_ga
        }

    def fetch_league_player_stats(self, league_id, season=2024):
        # Fetch top scorers and their stats for a specific league
        url = f"{self.base_url}/players/topscorers"
        params = {"league": league_id, "season": season}
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            api_response_data = data.get('response', [])
            
            # Send the raw data to the format function to make it clean
            return self.format_player_stats(api_response_data)
        except Exception as e:
            print(f"Error fetching player stats: {e}")
            return []

# Global instance used across the app (same pattern as `db` in database.py)
api_client = FootballAPI(os.getenv("FOOTBALL_API_KEY"))