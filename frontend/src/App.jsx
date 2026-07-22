import './App.css';
import TeamView from './components/TeamView';

function App() {
  const teamId = 541; // Real Madrid för tillfället

  return (
    <div className="app">
      <TeamView teamId={teamId} />
    </div>
  );
}

export default App;