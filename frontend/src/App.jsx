import { Routes, Route, useNavigate, useParams } from 'react-router-dom';
import './App.css';
import TeamPage from './pages/TeamPage';
import SearchBar from './components/SearchBar';
import HomePage from './pages/HomePage';

function App() {
  const navigate = useNavigate();

  // When the user clicks on a team in the search bar, update the URL.
  const handleTeamSelect = (id) => {
    navigate(`/teams/${id}`);
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-left">
          <h1 className="header-title" onClick={() => navigate('/')}>
            Football App
          </h1>
        </div>
        
        <SearchBar onTeamSelect={handleTeamSelect} />
      </header>
      
      <main>
        <Routes>
          {/* Home page */}
          <Route path="/" element={<HomePage />} />
          
          {/* Team page where :teamId is dynamic (e.g. /teams/541) */}
          <Route path="/teams/:teamId" element={<TeamPageWrapper />} />
        </Routes>
      </main>
    </div>
  );
}

// A small wrapper that extracts the team ID from the URL and passes it to TeamPage.
function TeamPageWrapper() {
  const { teamId } = useParams();
  return <TeamPage teamId={parseInt(teamId, 10)} />;
}

export default App;