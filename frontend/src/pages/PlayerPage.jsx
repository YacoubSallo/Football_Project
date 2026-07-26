import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { fetchPlayer } from '../services/api';

// Receives playerId as a prop from App.jsx wrapper
const PlayerPage = ({ playerId }) => {
  const navigate = useNavigate();
  const [playerData, setPlayerData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const getPlayer = async () => {
      setLoading(true);
      try {
        const data = await fetchPlayer(playerId);
        setPlayerData(data);
      } catch (error) {
        console.error("Failed to fetch player:", error);
      } finally {
        setLoading(false);
      }
    };
    
    getPlayer();
  }, [playerId]);

  if (loading) return <div>Loading player data...</div>;
  if (!playerData) return <div>Player not found.</div>;

  // Handle both API response structure and flat database structure
  const player = playerData.player || playerData;
  const stats = playerData.statistics?.[0]; // Get stats for primary league/season

  return (
    <div className="player-page-container" style={{ padding: '2rem', color: '#fff' }}>
      <button onClick={() => navigate(-1)} style={{ marginBottom: '1rem', cursor: 'pointer' }}>
        ← Back
      </button>

      {/* Hero Section */}
      <div style={{ display: 'flex', alignItems: 'center', backgroundColor: '#eab308', color: '#000', padding: '2rem', borderRadius: '12px' }}>
        <img 
          src={player.photo || player.photo_url} 
          alt={player.name} 
          style={{ width: '150px', height: '150px', borderRadius: '50%', objectFit: 'cover', marginRight: '2rem' }} 
        />
        <div>
          <h1 style={{ fontSize: '2.5rem', margin: 0 }}>{player.name}</h1>
          <h2 style={{ fontSize: '1.2rem', fontWeight: 'normal', margin: '0.5rem 0 0 0' }}>
            {stats?.team?.name || 'Unknown Team'}
          </h2>
        </div>
      </div>

      {/* Details & Characteristics */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '2rem', marginTop: '2rem' }}>
        
        {/* Left column: Personal Info */}
        <div style={{ backgroundColor: '#1e1e1e', padding: '1.5rem', borderRadius: '12px' }}>
          <h3>Personal Information</h3>
          <p><strong>Age:</strong> {player.age || 'N/A'} years</p>
          <p><strong>Nationality:</strong> {player.nationality || 'N/A'}</p>
          <p><strong>Height:</strong> {player.height || 'N/A'}</p>
          <p><strong>Weight:</strong> {player.weight || 'N/A'}</p>
        </div>

        {/* Right column: Player Characteristics / Stats */}
        <div style={{ backgroundColor: '#1e1e1e', padding: '1.5rem', borderRadius: '12px' }}>
          <h3>Position & Info</h3>
          <p><strong>Position:</strong> {stats?.games?.position || player.position || 'N/A'}</p>
          <p><strong>Jersey Number:</strong> {stats?.games?.number || 'N/A'}</p>
          <p><strong>Matches Played:</strong> {stats?.games?.appearences || 0}</p>
          <p><strong>Goals:</strong> {stats?.goals?.total || 0}</p>
        </div>
      </div>
    </div>
  );
};

export default PlayerPage;