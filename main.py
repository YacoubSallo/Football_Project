import os
from dotenv import load_dotenv
from database import DatabaseManager
from api_client import FootballAPI

def main():
    load_dotenv()
    db = DatabaseManager()
    api = FootballAPI(os.getenv("FOOTBALL_API_KEY"))
    target_id = 541 

    # --- TEAM INFO ---
    team = db.get_team(target_id)
    if not team:
        api_data = api.fetch_team_info(target_id)
        if api_data:
            db.save_team(api_data)
            team = db.get_team(target_id)

    if not team:
        print("Error: Could not retrieve team data.")
        return

    print(f"\n--- {team['name'].upper()} PROFILE ---")
    print(f"Founded: {team['founded']} | Stadium: {team['venue_name']} ({team['venue_capacity']})")

    # --- SQUAD ---
    squad = db.get_squad(target_id)
    if not squad:
        api_squad = api.fetch_squad(target_id)
        for p in api_squad:
            db.save_player(target_id, p)
        squad = db.get_squad(target_id)
    
    print(f"\nSquad: {len(squad)} players archived.")

    # --- FIXTURES ---
    fixtures = db.get_fixtures(target_id)
    if not fixtures:
        api_fixtures = api.fetch_fixtures(target_id, season=2024)
        for f in api_fixtures:
            db.save_fixture(target_id, f)
        fixtures = db.get_fixtures(target_id)

    print(f"Fixtures: {len(fixtures)} matches archived.")
    
    print("\n--- RECENT/UPCOMING MATCHES ---")
    for fix in fixtures[:10]:
        score = f"{fix['home_goals']} - {fix['away_goals']}" if fix['home_goals'] is not None else "TBD"
        date_short = fix['date'][:10]
        print(f"[{date_short}] {fix['home_team']} {score} {fix['away_team']}")

if __name__ == "__main__":
    main()