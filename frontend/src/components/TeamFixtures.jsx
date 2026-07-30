import React, { useState, useEffect } from 'react';
import './TeamFixtures.css';
import { fetchFixtures } from '../services/api';

export default function TeamFixtures({ teamId }) {
  const [fixtures, setFixtures] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const loadFixtures = async () => {
      try {
        setLoading(true);
        const data = await fetchFixtures(teamId);
        setFixtures(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    loadFixtures();
  }, [teamId]);

  if (loading) {
    return <div className="fixtures-loading">Loading fixtures...</div>;
  }

  if (error) { 
    return <div className="fixtures-error">Something went wrong: {error}</div>;
  }   

  if (!fixtures || fixtures.length === 0) {
    return <div className="fixtures-empty">No matches available.</div>;
  }

  return (
    <div className="fixtures-container">
      <div className="fixtures-list">
        {fixtures.map((match) => {
          // Format the date 
          const matchDate = new Date(match.date).toLocaleDateString('en-GB', {
            year: 'numeric',
            month: 'short',
            day: 'numeric'
          });

          return (
            <div key={match.fixture_id} className="fixture-card">
              <div className="fixture-header">
                <span className="fixture-league">{match.league_name}</span>
                <span className="fixture-date">{matchDate}</span>
              </div>
              
              <div className="fixture-teams">
                <div className="team-name home-team">
                  <span>{match.home_team}</span>
                  <img src={match.home_logo} alt={match.home_team} className="fixture-logo" />
                </div>
                
                <div className="fixture-score">
                  {match.home_goals !== null 
                    ? `${match.home_goals} - ${match.away_goals}` 
                    : match.status}
                </div>
                
                <div className="team-name away-team">
                  <img src={match.away_logo} alt={match.away_team} className="fixture-logo" />
                  <span>{match.away_team}</span>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}