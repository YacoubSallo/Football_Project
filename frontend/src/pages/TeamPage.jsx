import { useState, useEffect } from 'react';
import SquadList from '../components/SquadList';
import TeamFixtures from '../components/TeamFixtures';
import TeamTable from '../components/TeamTable';
import TeamStats from '../components/TeamStats';
import TeamNews from '../components/TeamNews';
import { fetchTeam } from '../services/api';

import './TeamPage.css';

export default function TeamPage({ teamId }) {
  const [team, setTeam] = useState(null);
  const [loading, setLoading] = useState(true);
  
  // Track the currently active tab. Default is 'squad'.
  const [activeTab, setActiveTab] = useState('squad');

  useEffect(() => {
    // Reset loading state and set tab back to 'squad' when the teamId changes
    setLoading(true);
    setActiveTab('squad');

    // Fetch the team data from the backend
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

  // Show a loading indicator while data is being fetched
  if (loading) {
    return <div style={{ textAlign: 'center', marginTop: '50px' }}>Loading Football App...</div>;
  }

  return (
    <div style={{ textAlign: 'center', fontFamily: 'Arial, sans-serif', marginTop: '50px' }}>
      {team ? (
        <div>
          {/* Top Section: Static Team Information */}
          <img src={team.logo_url} alt={team.name} style={{ width: '150px' }} />
          <h1>{team.name}</h1>
          <p><strong>Founded:</strong> {team.founded}</p>
          <p><strong>Stadium:</strong> {team.venue_name} ({team.venue_capacity} seats)</p>

          <hr style={{ margin: '30px auto', width: '50%' }} />

          {/* Navigation Menu: Tab Buttons with active state logic */}
          <div className="tabs-menu">
            <button 
              className={activeTab === 'squad' ? 'tab-button active' : 'tab-button'} 
              onClick={() => setActiveTab('squad')}
            >
              Squad
            </button>
            <button 
              className={activeTab === 'fixtures' ? 'tab-button active' : 'tab-button'} 
              onClick={() => setActiveTab('fixtures')}
            >
              Fixtures
            </button>
            <button 
              className={activeTab === 'table' ? 'tab-button active' : 'tab-button'} 
              onClick={() => setActiveTab('table')}
            >
              Table
            </button>
            <button 
              className={activeTab === 'stats' ? 'tab-button active' : 'tab-button'} 
              onClick={() => setActiveTab('stats')}
            >
              Stats
            </button>
            <button 
              className={activeTab === 'news' ? 'tab-button active' : 'tab-button'} 
              onClick={() => setActiveTab('news')}
            >
              News
            </button>
          </div>

          {/* Dynamic Content: Rendered based on the active tab */}
          <div>
            {activeTab === 'squad' && <SquadList teamId={teamId} />}
            {activeTab === 'fixtures' && <TeamFixtures teamId={teamId} />}
            {activeTab === 'table' && <TeamTable teamId={teamId} />}
            {activeTab === 'stats' && <TeamStats teamId={teamId} />}
            {activeTab === 'news' && <TeamNews teamId={teamId} />}
          </div>

        </div>
      ) : (
        <p>Could not load team data. Make sure your Python backend is running.</p>
      )}
    </div>
  );
}