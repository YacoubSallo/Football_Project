import requests

class FootballAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://v3.football.api-sports.io"
        self.headers = {"x-apisports-key": self.api_key}

    def fetch_team_info(self, team_id):
        """Calls the API to get specific team data."""
        url = f"{self.base_url}/teams"
        params = {"id": team_id}
        
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            if data.get('response'):
                return data['response'][0]
            return None
        except Exception as e:
            print(f"API Error: {e}")
            return None