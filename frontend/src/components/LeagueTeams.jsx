import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import './LeagueTeams.css';
import { fetchLeagueTeams } from '../services/api';

export default function LeagueTeams({ leagueId }) {
  const navigate = useNavigate();
  const [teams, setTeams] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    fetchLeagueTeams(leagueId)
      .then((data) => {
        setTeams(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Failed to fetch league teams:", err);
        setLoading(false);
      });
  }, [leagueId]);

  if (loading) return <p style={{ textAlign: "center" }}>Loading teams...</p>;

  return (
    <div className="league-teams-container">
      <ul className="league-teams-grid">
        {teams.map((team) => (
          <li
            key={team.team_id}
            className="league-team-card"
            onClick={() => navigate(`/teams/${team.team_id}`)}
          >
            {team.logo_url && (
              <img src={team.logo_url} alt={team.name} className="league-team-logo" />
            )}
            <h3 className="league-team-name">{team.name}</h3>
          </li>
        ))}
      </ul>
    </div>
  );
}