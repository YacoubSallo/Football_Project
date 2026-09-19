import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { fetchLeagueTopScorers } from '../services/api';
import './LeagueStats.css';

export default function LeagueStats({ leagueId }) {
  const [stats, setStats] = useState({ goals: [], assists: [], g_a: [] });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const navigate = useNavigate(); 

  useEffect(() => {
    const loadStats = async () => {
      try {
        setLoading(true);
        const data = await fetchLeagueTopScorers(leagueId);
        setStats(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    if (leagueId) {
      loadStats();
    }
  }, [leagueId]);

  if (loading) return <div className="stats-message">Loading player statistics...</div>;
  if (error) return <div className="stats-error">Error: {error}</div>;

  const renderLeaderboard = (title, players, mainStatKey) => (
    <div className="leaderboard-section">
      <h4>{title}</h4>
      <table className="stats-table">
        <thead>
          <tr>
            <th>Player</th>
            <th>Team</th>
            <th>{title.includes('G+A') ? 'G+A' : title.split(' ')[1]}</th>
          </tr>
        </thead>
        <tbody>
          {players.map((player, index) => (
            <tr 
              key={player.player_id || index}
              onClick={() => navigate(`/players/${player.player_id}`)}
              className="clickable-player-row"
            >
              <td className="player-cell">
                <span className="rank">{index + 1}</span>
                {player.photo && <img src={player.photo} alt={player.name} className="player-photo" />}
                {player.name}
              </td>
              <td>
                {player.team_logo && <img src={player.team_logo} alt={player.team_name} className="team-logo" />}
                {player.team_name}
              </td>
              <td className="stat-value">{player[mainStatKey]}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );

  return (
    <div className="stats-container">
      <h3>League Statistics</h3>
      
      <div className="leaderboards-wrapper">
        {renderLeaderboard('Top Goals', stats.goals, 'goals')}
        {renderLeaderboard('Top Assists', stats.assists, 'assists')}
        {renderLeaderboard('Top G+A', stats.g_a, 'g_a')}
      </div>
    </div>
  );
}