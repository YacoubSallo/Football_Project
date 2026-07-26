import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import './SquadList.css'; 
import { fetchSquad } from '../services/api';

// Receives teamId as a prop from App.jsx.
export default function SquadList({ teamId }) {
  const [squad, setSquad] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Set loading to true again if the team ID changes.
    setLoading(true); 
    
    fetchSquad(teamId)
      .then((data) => {
        setSquad(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Failed to fetch squad:", err);
        setLoading(false);
      });
  }, [teamId]); // Tells React to re-run the effect whenever the teamId changes.

  if (loading) return <p style={{textAlign: "center"}}>Loading player squad...</p>;

  return (
    <div className="squad-container">
      <h2 className="squad-title">First Team Squad</h2>
      
      <ul className="squad-grid">
        {squad.map((player) => (
          <li key={player.id} className="player-card">
            {/* Wrap the card content in a Link component for routing */}
            <Link 
              to={`/players/${player.id}`} 
              style={{ textDecoration: 'none', color: 'inherit', display: 'block' }}
            >
              {player.photo_url && (
                <img 
                  src={player.photo_url} 
                  alt={`${player.name} profile`} 
                  className="player-image" 
                />
              )}
              
              <h3 className="player-name">{player.name}</h3>
              <p className="player-position">{player.position}</p>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}