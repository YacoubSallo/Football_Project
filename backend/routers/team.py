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