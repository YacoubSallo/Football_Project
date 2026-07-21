import { useState, useEffect } from 'react';
import './SquadList.css'; 

export default function SquadList() {
  // Initialize state to store the fetched squad and handle the loading screen
  const [squad, setSquad] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch the squad data for Real Madrid from the backend
    fetch('http://127.0.0.1:8000/api/squad/541')
      .then((res) => res.json())
      .then((data) => {
        setSquad(data);
        setLoading(false);
      })
      .catch((err) => console.error("Failed to fetch squad:", err));
  }, []);

  // Display a fallback message while waiting for the API response
  if (loading) return <p style={{textAlign: "center"}}>Loading player squad...</p>;

  return (
    <div className="squad-container">
      <h2 className="squad-title">First Team Squad</h2>
      
      <ul className="squad-grid">
        {/* Map through the squad array and render a card for each player */}
        {squad.map((player) => (
          <li key={player.id} className="player-card">
            {/* Render the profile image if the URL exists in the database */}
            {player.photo_url && (
              <img 
                src={player.photo_url} 
                alt={`${player.name} profile`} 
                className="player-image" 
              />
            )}
            
            <h3 className="player-name">{player.name}</h3>
            <p className="player-position">{player.position}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}