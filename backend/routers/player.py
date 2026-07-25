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