from fastapi import APIRouter, HTTPException
from database import db
from api_client import api_client

router = APIRouter(
    prefix="/api",
    tags=["Player"]
)

@router.get("/player/{player_id}")
def get_player_info(player_id: int):
    """Fetches specific player details."""
    player_data = db.get_player(player_id)
    
    if not player_data:
        api_data = api_client.fetch_player_info(player_id)
        if api_data:
            if hasattr(db, 'save_player'):
                db.save_player(api_data)
            player_data = api_data
        else:
            raise HTTPException(status_code=404, detail="Player not found")
            
    return player_data

@router.get("/players")
def get_all_saved_players():
    """Fetches all saved players from the database for the search bar."""
    players_data = db.get_all_players()
    if not players_data:
        return []
    return players_data