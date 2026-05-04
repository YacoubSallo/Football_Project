import os
import requests
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()
API_KEY = os.getenv("FOOTBALL_API_KEY")

def test_connection():
    # URL for direct calls to the API-Sports servers
    url = "https://v3.football.api-sports.io/teams"
    
    # Headers for authentication
    headers = {
        "x-apisports-key": API_KEY
    }
    
    # Parameters to filter the request (ID 541 = Real Madrid)
    params = {"id": "541"}

    print("Attempting to connect to API-Football...")

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
        
        # Check if the response contains any data
        if data.get('response'):
            team_name = data['response'][0]['team']['name']
            print(f"Success! Connected to: {team_name}")
        else:
            print("Connection successful, but no team was found. Please check your API key or ID.")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    test_connection()