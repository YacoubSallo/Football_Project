import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database import DatabaseManager
from api_client import FootballAPI

# 1. Load environment variables and initialize external tools
load_dotenv()
db = DatabaseManager()
api = FootballAPI(os.getenv("FOOTBALL_API_KEY"))

# 2. Create the web server
app = FastAPI(title="App Backend")

# 3. CORS - Allow React app to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all frontends to connect (good during development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 4. Create "Endpoints" (web addresses that React can call)

@app.get("/api/team/{team_id}")
def get_team(team_id: int):
    """Fetches team information"""
    team = db.get_team(team_id)
    
    # If the team is not in the database, fetch from API and save
    if not team:
        api_data = api.fetch_team_info(team_id)
        if api_data:
            db.save_team(api_data)
            team = db.get_team(team_id)
        else:
            raise HTTPException(status_code=404, detail="Kunde inte hitta laget")
            
    return team

@app.get("/api/squad/{team_id}")
def get_squad(team_id: int):
    """Fetches the player squad"""
    squad = db.get_squad(team_id)
    
    if not squad:
        api_squad = api.fetch_squad(team_id)
        if api_squad:
            for p in api_squad:
                db.save_player(team_id, p)
            squad = db.get_squad(team_id)
        else:
            raise HTTPException(status_code=404, detail="Kunde inte hämta truppen")
            
    return {"count": len(squad), "players": squad}

@app.get("/api/fixtures/{team_id}")
def get_fixtures(team_id: int):
    """Fetches the match schedule"""
    fixtures = db.get_fixtures(team_id)
    
    if not fixtures:
        api_fixtures = api.fetch_fixtures(team_id, season=2024)
        if api_fixtures:
            for f in api_fixtures:
                db.save_fixture(team_id, f)
            fixtures = db.get_fixtures(team_id)
        else:
            raise HTTPException(status_code=404, detail="Kunde inte hämta matcher")
            
    return {"count": len(fixtures), "matches": fixtures}