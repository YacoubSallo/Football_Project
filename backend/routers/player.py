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
    bio info AND full aggregated season stats from the API if missing."""
    player_data = db.get_player(player_id)

    # If player is not in database
    if not player_data or player_data.get('nationality') is None or player_data.get('season_stats') is None:
        api_data = api_client.fetch_player_info(player_id)
        if not api_data:
            if not player_data:
                raise HTTPException(status_code=404, detail="Player not found.")
            return player_data

        player_info = api_data.get('player', {})
        stats_list = api_data.get('statistics', [])

        
        if not player_data:
            first_stat = stats_list[0] if stats_list else {}
            team_id = first_stat.get('team', {}).get('id')
            games_info = first_stat.get('games', {})
            db.save_player(team_id, {
                'id': player_info.get('id', player_id),
                'name': player_info.get('name'),
                'age': player_info.get('age'),
                'number': games_info.get('number'),
                'position': games_info.get('position') or 'Attacker',
                'photo': player_info.get('photo')
            })
            player_data = db.get_player(player_id)

        # Calculate the season stats
        season_stats = api_client.aggregate_player_season_stats(
            stats_list,
            default_position=player_data.get('position', 'Attacker')
        )

        details = {
            'nationality': player_info.get('nationality'),
            'height': player_info.get('height'),
            'weight': player_info.get('weight'),
            'injured': player_info.get('injured'),
            'season_stats': season_stats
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