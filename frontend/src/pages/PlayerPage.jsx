import { useState, useEffect } from 'react';
import { fetchPlayer } from '../services/api';

export default function PlayerPage({ playerId }) {
  const [player, setPlayer] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    fetchPlayer(playerId)
      .then((data) => {
        setPlayer(data);
        setLoading(false);
      })
      .catch((error) => {
        console.error('Error fetching player data:', error);
        setLoading(false);
      });
  }, [playerId]);

  if (loading) {
    return <div style={{ textAlign: 'center', marginTop: '50px' }}>Loading player...</div>;
  }

  return (
    <div style={{ textAlign: 'center', fontFamily: 'Arial, sans-serif', marginTop: '50px' }}>
      {player ? (
        <div>
          {player.photo_url && (
            <img src={player.photo_url} alt={player.name} style={{ width: '180px', borderRadius: '8px' }} />
          )}
          <h1>{player.name}</h1>
          <p><strong>Position:</strong> {player.position}</p>
          <p><strong>Age:</strong> {player.age}</p>
          <p><strong>Number:</strong> {player.number}</p>

          {player.nationality && (
            <p><strong>Nationality:</strong> {player.nationality}</p>
          )}
          {player.height && (
            <p><strong>Height:</strong> {player.height}</p>
          )}
          {player.weight && (
            <p><strong>Weight:</strong> {player.weight}</p>
          )}
          {player.injured !== null && player.injured !== undefined && (
            <p><strong>Injured:</strong> {player.injured ? 'Yes' : 'No'}</p>
          )}
        </div>
      ) : (
        <p>Could not load player data.</p>
      )}
    </div>
  );
}