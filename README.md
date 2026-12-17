# Football App

A full-stack football statistics web application inspired by platforms like FotMob and Forza. Users can search for clubs, national teams, players, and leagues in real time, browse squads and domestic league standings, explore top scorer/assist leaderboards, and view detailed player profiles with radar charts.

## Screenshots

| Player Profile & Radar Chart | League Leaderboards |
| :---: | :---: |
| ![Player Page](docs/player_page.png) | ![League Stats](docs/league_stats.png) |

| Team Page & Squad | Real-Time Search |
| :---: | :---: |
| ![Team Page](docs/team_page.png) | ![Search Bar](docs/search.png) |


## Key Features

- **Real-Time Database Search:** Search across clubs, national teams, players, and leagues directly from the header search bar, complete with logos and player photos.
- **Dedicated Pages & Client-Side Routing:** Built with `react-router-dom` supporting smooth navigation across:
  - `/` – Home page
  - `/teams/:teamId` – Team profile, squad list, and domestic league standings (filters out international `"World"` competitions like Europa League to prioritize the domestic table)
  - `/players/:playerId` – Player profile with aggregated season statistics across competitions, average season rating, and a position-based **Recharts** radar chart (normalized 0–100 index)
  - `/leagues/:leagueId` – League overview, participating teams, standings table, and **Stats** tab
- **League Statistics & Leaderboards:** Dedicated `Stats` tab on league pages displaying three Top 5 leaderboards (**Top Goals**, **Top Assists**, and **Top G+A**) with clickable rows linking directly to player profiles.
- **Smart Caching & Lazy Loading:** Base data for the top 10 leagues, their clubs (207 teams, 2024/25 season), and national teams is seeded locally into SQLite. Detailed squads, league topscorers, and aggregated player statistics are fetched on demand from API-Football and cached in SQLite to minimize API quota usage.

## Tech Stack

| Layer | Technology |
| --- | --- |
| **Frontend** | React, Vite, React Router (`react-router-dom`), Recharts, CSS |
| **Backend** | Python, FastAPI, Uvicorn, Requests, `python-dotenv` |
| **Database** | SQLite |
| **External API** | [API-Football (API-Sports)](https://www.api-football.com/) |

## Project Structure

```text
Football_Project/
├── backend/
│   ├── routers/
│   │   ├── team.py          # Team, squad, standings, and team-seeding routes
│   │   ├── player.py        # Player profile and aggregated stats routes
│   │   └── leagues.py       # League info, teams, standings, and topscorer routes
│   ├── api_client.py        # API-Football wrapper (lazy loading & stat normalization)
│   ├── database.py          # SQLite setup and caching helper functions
│   ├── main.py              # FastAPI entry point
│   └── requirements.txt     # Python dependencies
├── docs/                    # Screenshots for README documentation
├── frontend/
│   ├── src/
│   │   ├── components/      # Reusable UI (SearchBar, LeagueStats, SquadList, etc.)
│   │   ├── pages/           # HomePage, TeamPage, PlayerPage, LeaguePage
│   │   ├── services/
│   │   │   └── api.js       # Frontend API helper functions
│   │   ├── App.jsx          # App layout and route definitions
│   │   └── main.jsx
│   └── package.json         # Node dependencies
├── .env                     # Local environment variables (not committed)
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- **Python 3.x**
- **Node.js & npm**
- An API key from [API-Football (API-Sports)](https://www.api-football.com/)

### 1. Clone the repository

```bash
git clone https://github.com/YacoubSallo/Football_Project.git
cd Football_Project
```

### 2. Configure environment variables

Create a `.env` file in the **project root** (same level as `backend/` and `frontend/`) and add your API key:

```env
FOOTBALL_API_KEY=your_api_key_here
```

### 3. Set up and run the backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

- **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **Windows (CMD):**
  ```cmd
  venv\Scripts\activate
  ```
- **macOS / Linux:**
  ```bash
  source venv/bin/activate
  ```

Install dependencies and start the FastAPI server:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

The backend runs at `http://127.0.0.1:8000` (interactive API docs are available at `http://127.0.0.1:8000/docs`).

### 4. Seed the local database

Because `database.db` is excluded via `.gitignore`, a fresh empty database is created locally on first run. With the backend running, open these URLs in your browser once to populate SQLite with leagues, clubs, and national teams:

1. `http://127.0.0.1:8000/api/seed-top-10-leagues` *(seeds clubs from the top 10 leagues)*
2. `http://127.0.0.1:8000/api/seed-leagues-info` *(seeds league metadata)*
3. `http://127.0.0.1:8000/api/seed-national-teams` *(seeds national teams)*

> **Note:** On the free API-Football plan, rate limits per minute may apply. If a league is missing after seeding, wait a minute and revisit `/api/seed-leagues-info`. Players are cached automatically as soon as you open a team's page.

### 5. Set up and run the frontend

Open a new terminal window:

```bash
cd frontend
npm install
npm run dev
```

The app runs locally on your machine at `http://localhost:5173`.

## Selected API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/api/teams` | Returns all saved teams (clubs & national teams) from SQLite |
| `GET` | `/api/team/{team_id}` | Returns club/team info (lazy-loads from API-Football if not cached) |
| `GET` | `/api/squad/{team_id}` | Returns a team's squad (lazy-loads from API-Football if not cached) |
| `GET` | `/api/standings/{team_id}` | Returns domestic league standings for a club |
| `GET` | `/api/players` | Returns all saved players from SQLite (used by search) |
| `GET` | `/api/player/{player_id}` | Returns player profile, aggregated season totals, and radar index |
| `GET` | `/api/leagues` | Returns all saved leagues from SQLite |
| `GET` | `/api/leagues/{league_id}/topscorers` | Returns Top 5 leaderboards for goals, assists, and G+A |
| `GET` | `/api/seed-top-10-leagues` | Seeds clubs from the top 10 leagues into SQLite |
| `GET` | `/api/seed-leagues-info` | Seeds league metadata into SQLite |
| `GET` | `/api/seed-national-teams` | Seeds national teams into SQLite |


## Contributors

- **Yacoub Sallo** – [@YacoubSallo](https://github.com/YacoubSallo)
- **Kristoffer** – [@amsihk](https://github.com/amsihk)