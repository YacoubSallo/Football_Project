import { useState, useEffect } from 'react';
import SquadList from '../components/SquadList';
import { fetchTeam } from '../services/api';

export default function TeamPage({ teamId }) {
  const [team, setTeam] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchTeam(teamId)
      .then(data => {
        setTeam(data);
        setLoading(false);
      })
      .catch(error => {
        console.error('Error fetching team data:', error);
        setLoading(false);
      });
  }, [teamId]);

  if (loading) {
    return <div style={{ textAlign: 'center', marginTop: '50px' }}>Loading Football App...</div>;
  }

  return (
    <div style={{ textAlign: 'center', fontFamily: 'Arial, sans-serif', marginTop: '50px' }}>
      {team ? (
        <div>
          <img src={team.logo_url} alt={team.name} style={{ width: '150px' }} />
          <h1>{team.name}</h1>
          <p><strong>Founded:</strong> {team.founded}</p>
          <p><strong>Stadium:</strong> {team.venue_name} ({team.venue_capacity} seats)</p>

          <hr style={{ margin: '40px auto', width: '50%' }} />

          <SquadList teamId={teamId} />
        </div>
      ) : (
        <p>Could not load team data. Make sure your Python backend is running.</p>
      )}
    </div>
  );
}