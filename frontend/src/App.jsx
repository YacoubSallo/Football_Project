import { useState } from 'react'; 
import './App.css';
import TeamView from './components/TeamView';
import SearchBar from './components/SearchBar';

function App() {
  const [teamId, setTeamId] = useState(541);

  return (
    <div className="app">
      <SearchBar onTeamSelect={setTeamId} />
      
      <TeamView teamId={teamId} />
    </div>
  );
}

export default App;