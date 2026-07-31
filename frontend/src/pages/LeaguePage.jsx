import { useState, useEffect } from 'react';
import { fetchLeague } from '../services/api';

export default function LeaguePage({ leagueId }) {
  const [league, setLeague] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    fetchLeague(leagueId)
      .then((data) => {
        setLeague(data);
        setLoading(false);
      })
      .catch((error) => {
        console.error('Error fetching league data:', error);
        setLoading(false);
      });
  }, [leagueId]);

  if (loading) {
    return <div style={{ textAlign: 'center', marginTop: '50px' }}>Loading league...</div>;
  }

  return (
    <div style={{ textAlign: 'center', fontFamily: 'Arial, sans-serif', marginTop: '50px' }}>
      {league ? (
        <div>
          {league.logo_url && (
            <img src={league.logo_url} alt={league.name} style={{ width: '120px' }} />
          )}
          <h1>{league.name}</h1>
          <p><strong>Country:</strong> {league.country}</p>
          <p><strong>Type:</strong> {league.type}</p>
        </div>
      ) : (
        <p>Could not load league data.</p>
      )}
    </div>
  );
}