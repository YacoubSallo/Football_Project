from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import team, player, league

app = FastAPI(
    title="App API",
    description="Backend API for Football Project web application",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(team.router)
app.include_router(player.router)
app.include_router(league.router)


@app.get("/")
def root():
    return {"status": "online", "message": "Football Project API is running"}