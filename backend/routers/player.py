from fastapi import APIRouter, HTTPException
from database import db

router = APIRouter(
    prefix="/api",
    tags=["Player"]
)

@router.get("/player/{player_id}")
def get_player_info(player_id: int):
    """Fetches specific player details from DB."""
    player_data = db.get_player(player_id)
    
    if not player_data:
        raise HTTPException(status_code=404, detail="Player not found in database. Please fetch the squad first.")
        
    return player_data


@router.get("/players")
def get_all_players():
    """Fetches all saved players from the database, for the search bar."""
    players_data = db.get_all_players()
    if not players_data:
        return []
    return players_data