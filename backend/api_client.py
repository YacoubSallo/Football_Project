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

    def aggregate_player_season_stats(self, statistics_list, default_position="Attacker"):
        """Sums a players stats over all tournaments throughout the season 
        and calculates a 0-100 radar-value based on the position"""
        totals = {
            "appearances": 0,
            "lineups": 0,
            "minutes": 0,
            "goals": 0,
            "assists": 0,
            "shots_total": 0,
            "shots_on": 0,
            "passes_total": 0,
            "passes_key": 0,
            "dribbles_attempts": 0,
            "dribbles_success": 0,
            "duels_total": 0,
            "duels_won": 0,
            "tackles_total": 0,
            "interceptions": 0,
            "blocks": 0,
            "saves": 0,
            "goals_conceded": 0,
            "fouls_drawn": 0,
            "fouls_committed": 0,
            "yellow_cards": 0,
            "red_cards": 0,
            "penalties_scored": 0,
        }

        ratings = []
        competitions = []
        position = default_position


        for stat in statistics_list:
            if stat.get("league", {}).get("id") is None:
                continue
            games = stat.get("games", {})
            apps = games.get("appearences") or 0
            mins = games.get("minutes") or 0

            # Skip if minutes and appearences is 0
            if apps == 0 and mins == 0:
                continue

            if games.get("position") and not default_position:
                position = games.get("position")

            league_name = stat.get("league", {}).get("name")
            if league_name and league_name not in competitions:
                competitions.append(league_name)

            if games.get("rating"):
                try:
                    ratings.append(float(games["rating"]))
                except ValueError:
                    pass

            shots = stat.get("shots", {})
            goals = stat.get("goals", {})
            passes = stat.get("passes", {})
            tackles = stat.get("tackles", {})
            duels = stat.get("duels", {})
            dribbles = stat.get("dribbles", {})
            fouls = stat.get("fouls", {})
            cards = stat.get("cards", {})
            penalty = stat.get("penalty", {})

            totals["appearances"] += apps
            totals["lineups"] += games.get("lineups") or 0
            totals["minutes"] += mins
            totals["goals"] += goals.get("total") or 0
            totals["assists"] += goals.get("assists") or 0
            totals["saves"] += goals.get("saves") or 0
            totals["goals_conceded"] += goals.get("conceded") or 0
            totals["shots_total"] += shots.get("total") or 0
            totals["shots_on"] += shots.get("on") or 0
            totals["passes_total"] += passes.get("total") or 0
            totals["passes_key"] += passes.get("key") or 0
            totals["tackles_total"] += tackles.get("total") or 0
            totals["blocks"] += tackles.get("blocks") or 0
            totals["interceptions"] += tackles.get("interceptions") or 0
            totals["duels_total"] += duels.get("total") or 0
            totals["duels_won"] += duels.get("won") or 0
            totals["dribbles_attempts"] += dribbles.get("attempts") or 0
            totals["dribbles_success"] += dribbles.get("success") or 0
            totals["fouls_drawn"] += fouls.get("drawn") or 0
            totals["fouls_committed"] += fouls.get("committed") or 0
            totals["yellow_cards"] += cards.get("yellow") or 0
            totals["red_cards"] += cards.get("red") or 0
            totals["penalties_scored"] += penalty.get("scored") or 0

        avg_rating = round(sum(ratings) / len(ratings), 2) if ratings else None

        # Count per 90'
        nineties = max(totals["minutes"] / 90.0, 1.0)
        
        def clamp(val):
            return max(5, min(100, round(val)))

        
        shot_acc = (totals["shots_on"] / totals["shots_total"] * 100) if totals["shots_total"] > 0 else 0
        duel_win_pct = (totals["duels_won"] / totals["duels_total"] * 100) if totals["duels_total"] > 0 else 0
        dribble_pct = (totals["dribbles_success"] / totals["dribbles_attempts"] * 100) if totals["dribbles_attempts"] > 0 else 0

        # Build the radar chart based on position
        pos = (position or "Attacker").lower()
        if "goalkeeper" in pos:
            saves_p90 = totals["saves"] / nineties
            conceded_p90 = totals["goals_conceded"] / nineties
            save_pct = (totals["saves"] / (totals["saves"] + totals["goals_conceded"]) * 100) if (totals["saves"] + totals["goals_conceded"]) > 0 else 0
            radar = [
                {"metric": "Save %", "value": clamp(save_pct)},
                {"metric": "Saves Vol.", "value": clamp((saves_p90 / 4.0) * 100)},
                {"metric": "Distribution", "value": clamp(((totals["passes_total"] / nineties) / 35.0) * 100)},
                {"metric": "Goal Prev.", "value": clamp(100 - (conceded_p90 / 2.5) * 100)},
                {"metric": "Duels Won %", "value": clamp(duel_win_pct)},
                {"metric": "Experience", "value": clamp((totals["minutes"] / 3000.0) * 100)},
            ]
        elif "defender" in pos:
            radar = [
                {"metric": "Tackles", "value": clamp(((totals["tackles_total"] / nineties) / 2.8) * 100)},
                {"metric": "Interceptions", "value": clamp(((totals["interceptions"] / nineties) / 2.2) * 100)},
                {"metric": "Duels Won %", "value": clamp(duel_win_pct)},
                {"metric": "Blocks", "value": clamp(((totals["blocks"] / nineties) / 1.5) * 100)},
                {"metric": "Ball Prog.", "value": clamp(((totals["passes_total"] / nineties) / 65.0) * 100)},
                {"metric": "Discipline", "value": clamp(100 - ((totals["fouls_committed"] / nineties) / 2.5) * 100)},
            ]
        elif "midfielder" in pos:
            radar = [
                {"metric": "Creativity", "value": clamp((((totals["passes_key"] + totals["assists"]) / nineties) / 2.8) * 100)},
                {"metric": "Passing Vol.", "value": clamp(((totals["passes_total"] / nineties) / 70.0) * 100)},
                {"metric": "Dribbling", "value": clamp(((totals["dribbles_success"] / nineties) / 2.2) * 100)},
                {"metric": "Defending", "value": clamp((((totals["tackles_total"] + totals["interceptions"]) / nineties) / 3.5) * 100)},
                {"metric": "Duels Won %", "value": clamp(duel_win_pct)},
                {"metric": "Goal Threat", "value": clamp((((totals["goals"] + totals["assists"]) / nineties) / 0.7) * 100)},
            ]
        else:  # Attacker / Forward
            radar = [
                {"metric": "Finishing", "value": clamp(((totals["goals"] / nineties) / 0.95) * 100)},
                {"metric": "Shot Volume", "value": clamp(((totals["shots_total"] / nineties) / 4.2) * 100)},
                {"metric": "Shot Accuracy", "value": clamp(shot_acc)},
                {"metric": "Creativity", "value": clamp((((totals["passes_key"] + totals["assists"]) / nineties) / 2.2) * 100)},
                {"metric": "Dribbling", "value": clamp(((totals["dribbles_success"] / nineties) / 2.5) * 100)},
                {"metric": "Physicality", "value": clamp(duel_win_pct)},
            ]

        return {
            "totals": totals,
            "rating": avg_rating,
            "competitions": competitions,
            "radar": radar
        }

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