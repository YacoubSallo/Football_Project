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
        print(f"\nChecking squad for {team['name']}...")
        squad = db.get_squad(target_id)

        if not squad:
            print("Squad not found locally. Calling API...")
            api_squad = api.fetch_squad(target_id)
            for p in api_squad:
                db.save_player(target_id, p)
            squad = db.get_squad(target_id)

        print(f"Found {len(squad)} players in the squad.")
        for player in squad: # Visa de första 5 spelarna som ett test
            print(f"- {player['name']} ({player['position']}) - #{player['number']}")
            
    else:
        print("Error: Could not retrieve team data. Skipping squad check.")

if __name__ == "__main__":
    main()