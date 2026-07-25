from fastapi import APIRouter, HTTPException
from database import db
from api_client import api_client

router = APIRouter(
    prefix="/api",
    tags=["Team & Squad"]
)

@router.get("/team/{team_id}")
def get_team_info(team_id: int):
    """Fetches information about the club."""
    team_data = db.get_team(team_id)
    
    if not team_data:
        api_data = api_client.fetch_team_info(team_id)
        if api_data:
            db.save_team(api_data)
            team_data = db.get_team(team_id)
        else:
            raise HTTPException(status_code=404, detail="Team not found")
            
    return team_data


@router.get("/squad/{team_id}")
def get_squad_info(team_id: int):
    """Fetches squad details."""
    squad_data = db.get_squad(team_id)
    
    if not squad_data:
        api_data = api_client.fetch_squad(team_id)
        if api_data:
            db.save_squad(team_id, api_data)
            squad_data = db.get_squad(team_id)
        else:
            raise HTTPException(status_code=404, detail="Squad not found")
            
    return squad_data

@router.get("/teams")
def get_all_teams():
    """Fetches all saved teams from the database for the search bar."""
    teams_data = db.get_all_teams()
    if not teams_data:
        return []
    return teams_data

@router.get("/seed-top-10-leagues")
def seed_top_10_leagues():
    """Fetches the top 10 football leagues based on official power rankings."""
    top_10_leagues = [
        39,   # 1. Premier League (England)
        135,  # 2. Serie A (Italy)
        140,  # 3. LaLiga (Spain)
        61,   # 4. Ligue 1 (France)
        78,   # 5. Bundesliga (Germany)
        144,  # 6. Pro League (Belgium - Jupiler Pro League)
        40,   # 7. Championship (England Tier 2)
        94,   # 8. Liga Portugal (Primeira Liga)
        71,   # 9. Serie A (Brazil)
        253   # 10. MLS (USA)
    ]
    
    total_saved = 0
    successful_leagues = 0
    
    for league_id in top_10_leagues:
        try:
            # Fetch teams for the league using the 2024 season
            teams_data = api_client.fetch_league_teams(league_id, season=2024)
            if teams_data:
                for item in teams_data:
                    # Save each team to the database
                    db.save_team(item)
                    total_saved += 1
                successful_leagues += 1
        except Exception as e:
            print(f"Error fetching league {league_id}: {e}")

    return {
        "message": f"Done! Saved teams from {successful_leagues} out of 10 power-ranked leagues. Total {total_saved} teams saved."
    }