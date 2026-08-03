import React, { useState, useEffect } from 'react';
import { fetchLeagueTopScorers } from '../services/api';
import './LeagueStats.css';

export default function LeagueStats({ leagueId }) {
  // State for storing player stats, loading status, and potential errors
  const [players, setPlayers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const loadStats = async () => {
      try {
        setLoading(true);
        
        // Fetch formatted data from the thick backend
        const data = await fetchLeagueTopScorers(leagueId);
        setPlayers(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    if (leagueId) {
      loadStats();
    }
  }, [leagueId]); // Re-run effect when leagueId changes

  if (loading) {
    return <div className="stats-message">Loading player statistics...</div>;
  }

  if (error) {
    return <div className="stats-error">Something went wrong: {error}</div>;
  }

  if (!players || players.length === 0) {
    return <div className="stats-message">No statistics available for this league.</div>;
  }

  return (
    <div className="stats-container">
      <h3>Top Scorers (G+A)</h3>
      <table className="stats-table">
        <thead>
          <tr>
            <th>Player</th>
            <th>Team</th>
            <th>Goals</th>
            <th>Assists</th>
            <th>G+A</th>
          </tr>
        </thead>
        <tbody>
          {/* Map through the players array received from FastAPI */}
          {players.map((player, index) => (
            <tr key={player.player_id || index}>
              <td className="player-cell">
                {/* Render player photo if available from the backend */}
                {player.photo && (
                  <img 
                    src={player.photo} 
                    alt={player.name} 
                    className="player-photo"
                  />
                )}
                {player.name}
              </td>
              <td>
                {/* Render team logo if available from the backend */}
                {player.team_logo && (
                  <img 
                    src={player.team_logo} 
                    alt={player.team_name} 
                    className="team-logo"
                  />
                )}
                {player.team_name}
              </td>
              <td>{player.goals}</td>
              <td>{player.assists}</td>
              <td className="total-ga">{player.g_a}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}