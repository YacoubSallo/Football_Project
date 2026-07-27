import React, { useState, useEffect } from 'react';
import './TeamTable.css';
import { fetchStandings } from '../services/api';



export default function TeamTable({ teamId }) {
  const [standings, setStandings] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // Fetch data from the backend API using our services folder
    const loadStandings = async () => {
      try {
        setLoading(true);
        const data = await fetchStandings(teamId);
        
        // API returns a nested array for standings, so we extract the inner list
        if (data.standings && data.standings.length > 0) {
          setStandings(data.standings[0]);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    loadStandings();
  }, [teamId]); // Re-run effect when teamId changes

  if (loading) {
    return <div className="table-loading">Loading standings...</div>;
  }

  if (error) { 
    return <div className="table-error">An error occurred: {error}</div>;
  }   

  if (!standings || standings.length === 0) {
    return <div>No standings available.</div>;
  }

  return (
    <div className="table-container">
      <table className="league-table">
        <thead>
          <tr>
            <th>#</th>
            <th className="team-col">Club</th>
            <th title="Played">P</th>
            <th title="Won">W</th>
            <th title="Drawn">D</th>
            <th title="Lost">L</th>
            <th title="Goal Difference">GD</th>
            <th title="Points">Pts</th>
          </tr>
        </thead>
        <tbody>
          {standings.map((row) => (
            <tr 
              key={row.team.id} 
              // Highlight the row if it's the currently viewed team
              className={row.team.id === parseInt(teamId) ? 'highlight-row' : ''}
            >
              <td>{row.rank}</td>
              <td className="team-col">
                <img src={row.team.logo} alt={row.team.name} className="table-logo" />
                <span>{row.team.name}</span>
              </td>
              <td>{row.all.played}</td>
              <td>{row.all.win}</td>
              <td>{row.all.draw}</td>
              <td>{row.all.lose}</td>
              <td>{row.goalsDiff}</td>
              <td className="points-col">{row.points}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}