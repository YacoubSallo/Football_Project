import os
from dotenv import load_dotenv
from database import DatabaseManager
from api_client import FootballAPI

def main():
    load_dotenv()
    
    # Initialize our components
    db = DatabaseManager()
    api = FootballAPI(os.getenv("FOOTBALL_API_KEY"))
    
    # Example: Check for Real Madrid (541)
    target_id = 541 
    
    print(f"Checking records for ID: {target_id}...")

    # logic: Database first, then API
    team = db.get_team(target_id)
    
    if not team:
        print("Data not found locally. Fetching from API...")
        api_data = api.fetch_team_info(target_id)
        if api_data:
            db.save_team(api_data)
            team = db.get_team(target_id) # Reload from DB to get the clean format

    if team:
        print(f"--- Team Profile ---")
        print(f"Name: {team['name']}")
        print(f"Founded: {team['founded']}")
        print(f"Home Ground: {team['venue_name']} (Capacity: {team['venue_capacity']})")
    else:
        print("Error: Could not retrieve team data.")

if __name__ == "__main__":
    main()