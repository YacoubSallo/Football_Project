import { Routes, Route, useNavigate, useParams } from 'react-router-dom';
import './App.css';
import TeamPage from './pages/TeamPage';
import PlayerPage from './pages/PlayerPage';
import LeaguePage from './pages/LeaguePage';
import SearchBar from './components/SearchBar';
import HomePage from './pages/HomePage';

function App() {
  const navigate = useNavigate();

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-left">
          <h1 className="header-title" onClick={() => navigate('/')}>
            Football App
          </h1>
        </div>
        
        <SearchBar />
      </header>
      
      <main>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/teams/:teamId" element={<TeamPageWrapper />} />
          <Route path="/players/:playerId" element={<PlayerPageWrapper />} />
          <Route path="/leagues/:leagueId" element={<LeaguePageWrapper />} />
        </Routes>
      </main>
    </div>
  );
}

function TeamPageWrapper() {
  const { teamId } = useParams();
  return <TeamPage teamId={parseInt(teamId, 10)} />;
}

function PlayerPageWrapper() {
  const { playerId } = useParams();
  return <PlayerPage playerId={parseInt(playerId, 10)} />;
}

function LeaguePageWrapper() {
  const { leagueId } = useParams();
  return <LeaguePage leagueId={parseInt(leagueId, 10)} />;
}

export default App;