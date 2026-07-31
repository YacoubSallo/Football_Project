import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import './SearchBar.css';
import { fetchTeams, fetchPlayers } from '../services/api';

export default function SearchBar() {
  const navigate = useNavigate();
  const [searchTerm, setSearchTerm] = useState("");
  const [teams, setTeams] = useState([]);
  const [players, setPlayers] = useState([]);

  // Fetch all teams and players once when the component mounts
  useEffect(() => {
    async function loadData() {
      try {
        const [teamsData, playersData] = await Promise.all([
          fetchTeams(),
          fetchPlayers(),
        ]);
        setTeams(teamsData);
        setPlayers(playersData);
      } catch (error) {
        console.error("Failed to load search data:", error);
      }
    }
    loadData();
  }, []);

  // Filter teams the same way as before (matches from the start of the name)
  const filteredTeams = teams
    .filter((team) => team.name.toLowerCase().startsWith(searchTerm.toLowerCase()))
    .map((team) => ({
      type: 'team',
      id: team.team_id,
      name: team.name,
      image: team.logo_url,
    }));

  // Filter players using "includes" instead of "startsWith", since player names
  // are often stored with an abbreviated first name (e.g. "V. van Dijk")
  const filteredPlayers = players
    .filter((player) => player.name.toLowerCase().includes(searchTerm.toLowerCase()))
    .map((player) => ({
      type: 'player',
      id: player.player_id,
      name: player.name,
      image: player.photo_url,
    }));

  const results = [...filteredTeams, ...filteredPlayers];

  const handleSelect = (result) => {
    if (result.type === 'team') {
      navigate(`/teams/${result.id}`);
    } else {
      navigate(`/players/${result.id}`);
    }
    setSearchTerm("");
  };

  return (
    <div className="search-container">
      <input
        type="text"
        placeholder="Search for a team or player..."
        className="search-input"
        value={searchTerm}
        onChange={(e) => setSearchTerm(e.target.value)}
      />
      
      {searchTerm.length > 0 && (
        <ul className="search-dropdown">
          {results.map((result) => (
            <li 
              key={`${result.type}-${result.id}`} 
              className="search-result-item"
              onClick={() => handleSelect(result)}
            >
              {result.image ? (
                <img src={result.image} alt="" className="result-image" />
              ) : (
                <div className="result-image-placeholder" />
              )}
              <span className="result-name">{result.name}</span>
              <span className="result-type">({result.type})</span>
            </li>
          ))}
          
          {results.length === 0 && (
            <li className="no-results">No results found...</li>
          )}
        </ul>
      )}
    </div>
  );
}