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
        
    def fetch_squad(self, team_id):
        """Fetches the current squad for a specific team."""
        url = f"{self.base_url}/players/squads"
        params = {"team": team_id}
        
        try:
            response = requests.get(url, headers=self.headers, params=params)
            data = response.json()
            
            # Fånga upp och visa om API:et klagar på något (t.ex. fel nyckel eller quota)
            if data.get('errors'):
                print(f"API gav ett felmeddelande: {data['errors']}")
                
            # Denna endpoint returnerar laget som första element, och inuti det finns 'players'
            if data.get('response'):
                return data['response'][0]['players']
            return []
        except Exception as e:
            print(f"API Error fetching squad: {e}")
            return []