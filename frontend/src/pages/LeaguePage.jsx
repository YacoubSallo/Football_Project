import { useState, useEffect } from 'react';
import LeagueTeams from '../components/LeagueTeams';
import LeagueTable from '../components/LeagueTable';
import LeagueStats from '../components/LeagueStats';
import { fetchLeague } from '../services/api';
import './TeamPage.css';

export default function LeaguePage({ leagueId }) {
  const [league, setLeague] = useState(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('teams');

  useEffect(() => {
    setLoading(true);
    setActiveTab('teams');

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

          <hr style={{ margin: '30px auto', width: '50%' }} />

          <div className="tabs-menu">
            <button
              className={activeTab === 'teams' ? 'tab-button active' : 'tab-button'}
              onClick={() => setActiveTab('teams')}
            >
              Teams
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

          <div>
            {activeTab === 'teams' && <LeagueTeams leagueId={leagueId} />}
            {activeTab === 'fixtures' && <p style={{ marginTop: '30px' }}>Coming soon.</p>}
            {activeTab === 'table' && <LeagueTable leagueId={leagueId} />}
            {activeTab === 'stats' && <LeagueStats leagueId={leagueId} />}
            {activeTab === 'news' && <p style={{ marginTop: '30px' }}>Coming soon.</p>}
          </div>
        </div>
      ) : (
        <p>Could not load league data.</p>
      )}
    </div>
  );
}