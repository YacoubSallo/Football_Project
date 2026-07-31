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