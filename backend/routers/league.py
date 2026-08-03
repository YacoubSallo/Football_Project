from fastapi import APIRouter, HTTPException
from database import db
from api_client import api_client

router = APIRouter(
    prefix="/api",
    tags=["League"]
)

@router.get("/league/{league_id}")
def get_league_info(league_id: int):
    """Fetches basic information about a specific league."""
    league_data = db.get_league(league_id)

    if not league_data:
        api_data = api_client.fetch_league_info(league_id)
        if api_data:
            db.save_league(api_data)
            league_data = db.get_league(league_id)
        else:
            raise HTTPException(status_code=404, detail="League not found")

    return league_data


@router.get("/leagues")
def get_all_leagues():
    """Fetches all saved leagues from the database, for the search bar."""
    leagues_data = db.get_all_leagues()
    if not leagues_data:
        return []
    return leagues_data


@router.get("/league/{league_id}/teams")
def get_league_teams(league_id: int):
    """Fetches all teams that play in a specific league."""
    season = 2024
    teams_data = db.get_teams_by_league(league_id)

    if not teams_data:
        api_data = api_client.fetch_league_teams(league_id, season=season)
        if api_data:
            for item in api_data:
                db.save_team(item, league_id=league_id)
            teams_data = db.get_teams_by_league(league_id)
        else:
            raise HTTPException(status_code=404, detail="Teams not found for this league")

    return teams_data


@router.get("/league/{league_id}/standings")
def get_league_standings(league_id: int):
    """Fetches the full standings table for a specific league."""
    season = 2024

    cached_standings = db.get_standings_by_league(league_id, season)
    if cached_standings:
        if len(cached_standings.get('standings', [[]])[0]) > 1:
            return cached_standings

    full_league_data = api_client.fetch_standings(league_id, season)

    if full_league_data and len(full_league_data) > 0:
        league_data = full_league_data[0]['league']
        db.save_standings(league_id, season, league_data)
        return league_data

    raise HTTPException(status_code=404, detail="Standings not found for this league")


@router.get("/seed-leagues-info")
def seed_leagues_info():
    """Fetches and saves basic info (name, logo, country) for the same top 10
    power-ranked leagues used in seed_top_10_leagues, so they're searchable
    right away without needing a team visit first."""
    top_10_leagues = [39, 135, 140, 61, 78, 144, 40, 94, 71, 253]

    total_saved = 0
    for league_id in top_10_leagues:
        try:
            league_data = api_client.fetch_league_info(league_id)
            if league_data:
                db.save_league(league_data)
                total_saved += 1
        except Exception as e:
            print(f"Error fetching league info {league_id}: {e}")

    return {"message": f"Done! Saved info for {total_saved} out of 10 leagues."}


@router.get("/leagues/search")
def search_leagues(name: str):
    """Dev tool: search API-Football for a tournament by name to find its
    correct league_id (e.g. ?name=Copa America), before hardcoding it into
    a seed list. Doesn't save anything to the database."""
    results = api_client.search_leagues(name)
    return [
        {
            "league_id": item['league']['id'],
            "name": item['league']['name'],
            "type": item['league']['type'],
            "country": item['country']['name'],
        }
        for item in results
    ]

@router.get("/leagues/{league_id}/topscorers")
def get_league_top_scorers(league_id: int, season: int = 2024):
    """Fetches player stats including goals and assists for the league"""
    
    # Check if we already have the formatted stats in our SQLite cache
    cached_stats = db.get_player_stats_by_league(league_id, season)
    if cached_stats:
        return cached_stats
        
    # If not in cache, fetch and format data using the API client
    stats_data = api_client.fetch_league_player_stats(league_id, season)
    
    # Save the processed data to the database to prevent future API calls
    if stats_data:
        db.save_player_stats(league_id, season, stats_data)
        
    return stats_data