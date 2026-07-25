import { useState } from 'react';
import './App.css';
import TeamView from './components/TeamView';
import SearchBar from './components/SearchBar';
import HomeView from './components/HomeView';
import BackButton from './components/BackButton';

function App() {
  const [history, setHistory] = useState([null]);
  const currentTeamId = history[history.length - 1];

  const handleTeamSelect = (id) => {
    setHistory([...history, id]);
  };

  const handleBack = () => {
    if (history.length > 1) {
      setHistory(history.slice(0, -1));
    }
  };

  const handleHome = () => {
    setHistory([null]);
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-left">
          <BackButton 
            onBack={handleBack} 
            canGoBack={history.length > 1} 
          />
          <h1 className="header-title" onClick={handleHome}>
            Football App
          </h1>
        </div>
        
        <SearchBar onTeamSelect={handleTeamSelect} />
      </header>
      
      <main>
        {currentTeamId ? (
          <TeamView teamId={currentTeamId} />
        ) : (
          <HomeView />
        )}
      </main>
    </div>
  );
}

export default App;