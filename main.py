import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from database import DatabaseManager
from api_client import FootballAPI

# 1. Ladda miljövariabler och initiera externa verktyg
load_dotenv()
db = DatabaseManager()
api = FootballAPI(os.getenv("FOOTBALL_API_KEY"))

# 2. Skapa själva webbservern
app = FastAPI(title="Madridista AI Backend")

# 3. CORS - Tillåt din React-app att prata med denna backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Tillåter alla fronends att ansluta (bra under utveckling)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 4. Skapa dina "Endpoints" (webbadresser som React kan anropa)

@app.get("/api/team/{team_id}")
def get_team(team_id: int):
    """Hämtar klubbinformation"""
    team = db.get_team(team_id)
    
    # Om laget inte finns i databasen, hämta från API och spara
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
    """Hämtar spelartruppen"""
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
    """Hämtar spelschemat"""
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