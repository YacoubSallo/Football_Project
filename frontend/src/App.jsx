import { useState, useEffect } from 'react'
import './App.css'
import SquadList from './components/SquadList' // Import from component folder

function App() {
  const [team, setTeam] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('http://127.0.0.1:8000/api/team/541')
      .then(response => response.json())
      .then(data => {
        setTeam(data);
        setLoading(false);
      })
      .catch(error => {
        console.error('Error fetching team data:', error);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return <div style={{ textAlign: 'center', marginTop: '50px' }}>Loading Madridista AI...</div>;
  }

  return (
    <div style={{ textAlign: 'center', fontFamily: 'Arial, sans-serif', marginTop: '50px' }}>
      {team ? (
        <div>
          {/* Display team logo and name */}
          <img src={team.logo_url} alt={team.name} style={{ width: '150px' }} />
          <h1>{team.name}</h1>
          <p><strong>Founded:</strong> {team.founded}</p>
          <p><strong>Stadium:</strong> {team.venue_name} ({team.venue_capacity} seats)</p>

          <hr style={{ margin: '40px auto', width: '50%' }} />

          {/* Render the SquadList component here */}
          <SquadList />
        </div>
      ) : (
        <p>Could not load team data. Make sure your Python backend is running.</p>
      )}
    </div>
  );
}

export default App;