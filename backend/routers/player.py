from fastapi import APIRouter, HTTPException
from database import db
from api_client import api_client

router = APIRouter(
    prefix="/api",
    tags=["Player"]
)

@router.get("/player/{player_id}")
def get_player_info(player_id: int):
    """Fetches specific player details from DB, enriching with detailed
    bio info from the API the first time this player's page is visited."""
    player_data = db.get_player(player_id)
    
    if not player_data:
        raise HTTPException(status_code=404, detail="Player not found in database. Please fetch the squad first.")

    # If we haven't fetched the richer bio info yet, do it now (one API call, cached after this)
    if player_data.get('nationality') is None:
        api_data = api_client.fetch_player_info(player_id)
        if api_data:
            player_info = api_data['player']
            details = {
                'nationality': player_info.get('nationality'),
                'height': player_info.get('height'),
                'weight': player_info.get('weight'),
                'injured': player_info.get('injured'),
            }
            db.save_player_details(player_id, details)
            player_data = db.get_player(player_id)
        
    return player_data


@router.get("/players")
def get_all_players():
    """Fetches all saved players from the database, for the search bar."""
    players_data = db.get_all_players()
    if not players_data:
        return []
    return players_data