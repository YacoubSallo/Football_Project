import { useState, useEffect } from 'react'
import './App.css'

function App() {
  // State to store team data
  const [team, setTeam] = useState(null);
  const [loading, setLoading] = useState(true);

  // Fetch team data from the FastAPI backend when the component loads
  useEffect(() => {
    // Calling the Python backend for Real Madrid (ID 541)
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

  // Show a loading text while fetching data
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
        </div>
      ) : (
        <p>Could not load team data. Make sure your Python backend is running.</p>
      )}
    </div>
  );
}

export default App;