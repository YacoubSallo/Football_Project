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
                    # Save each team, tagging it with this league_id so the
                    # League page can later look up "all teams in this league"
                    db.save_team(item, league_id=league_id)
                    total_saved += 1
                successful_leagues += 1
        except Exception as e:
            print(f"Error fetching league {league_id}: {e}")

    return {
        "message": f"Done! Saved teams from {successful_leagues} out of 10 power-ranked leagues. Total {total_saved} teams saved."
    }

@router.get("/standings/{team_id}")
def get_team_standings(team_id: int):
    """Fetches full domestic league standings dynamically for any team."""
    season = 2024 
    
    # 1. Check if we already have this team's league cached
    cached_standings = db.get_standings_by_team(team_id, season)
    if cached_standings and len(cached_standings.get('standings', [[]])[0]) > 1:
        return cached_standings
        
    # 2. Fetch the team's standings to find their league_id
    team_api_data = api_client.fetch_standings_by_team(team_id, season)
    
    if team_api_data and len(team_api_data) > 0:
        # Filter out the domestic league (where the country is NOT 'World')
        domestic_leagues = [
            item for item in team_api_data 
            if item.get('league', {}).get('country') != 'World'
        ]
        
        # If we find a domestic league, we’ll take it; otherwise, we’ll take what’s available.
        chosen_item = domestic_leagues[0] if domestic_leagues else team_api_data[0]
        league_id = chosen_item['league']['id']
        
        # 3. Fetch the ENTIRE table for that specific domestic league
        full_league_data = api_client.fetch_standings(league_id, season)
        
        if full_league_data and len(full_league_data) > 0:
            league_data = full_league_data[0]['league']
            
            # Save the FULL league table to the database
            db.save_standings(league_id, season, league_data)
            
            return league_data
            
    raise HTTPException(status_code=404, detail="Standings not found for this team")

@router.get("/fixtures/{team_id}")
def get_team_fixtures(team_id: int):
    """Fetches all fixtures for a specific team."""
    # 1. Check if we already have the fixtures in the local database
    fixtures_data = db.get_fixtures(team_id)
    
    # 2. If no fixtures are found locally, fetch them from the API
    if not fixtures_data:
        api_data = api_client.fetch_fixtures(team_id, season=2024)
        
        if api_data:
            # 3. Save each match/fixture to the database
            for match in api_data:
                db.save_fixture(team_id, match)
            
            # 4. Fetch from the database again to ensure consistent formatting
            fixtures_data = db.get_fixtures(team_id)
        else:
            raise HTTPException(status_code=404, detail="Fixtures not found for this team")
            
    return fixtures_data

@router.get("/seed-national-teams")
def seed_national_teams():
    """Seeds national teams by fetching all teams that competed in the
    2022 World Cup (league_id=1). We use 2022 instead of 2026 here because
    our API-Football free plan only covers seasons 2022-2024 - the 2026
    World Cup isn't accessible on this plan."""
    world_cup_league_id = 1
    season = 2022

    teams_data = api_client.fetch_league_teams(world_cup_league_id, season=season)

    total_saved = 0
    for item in teams_data:
        db.save_team(item)
        total_saved += 1

    return {"message": f"Done! Saved {total_saved} national teams from the 2022 World Cup."}