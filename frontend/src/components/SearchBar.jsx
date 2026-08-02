import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import './SearchBar.css';
import { fetchTeams, fetchPlayers, fetchLeagues } from '../services/api';

export default function SearchBar() {
  const navigate = useNavigate();
  const [searchTerm, setSearchTerm] = useState("");
  const [teams, setTeams] = useState([]);
  const [players, setPlayers] = useState([]);
  const [leagues, setLeagues] = useState([]);

  useEffect(() => {
    async function loadData() {
      try {
        const [teamsData, playersData, leaguesData] = await Promise.all([
          fetchTeams(),
          fetchPlayers(),
          fetchLeagues(),
        ]);
        setTeams(teamsData);
        setPlayers(playersData);
        setLeagues(leaguesData);
      } catch (error) {
        console.error("Failed to load search data:", error);
      }
    }
    loadData();
  }, []);

  const filteredTeams = teams
    .filter((team) => team.name.toLowerCase().startsWith(searchTerm.toLowerCase()))
    .map((team) => ({
      type: 'team',
      national: !!team.national,
      id: team.team_id,
      name: team.name,
      image: team.logo_url,
    }));

  const filteredPlayers = players
    .filter((player) => player.name.toLowerCase().includes(searchTerm.toLowerCase()))
    .map((player) => ({
      type: 'player',
      id: player.player_id,
      name: player.name,
      image: player.photo_url,
    }));

  const filteredLeagues = leagues
    .filter((league) => league.name.toLowerCase().includes(searchTerm.toLowerCase()))
    .map((league) => ({
      type: 'league',
      id: league.league_id,
      name: league.name,
      image: league.logo_url,
    }));

  const results = [...filteredTeams, ...filteredPlayers, ...filteredLeagues];

  const handleSelect = (result) => {
    if (result.type === 'team') {
      navigate(`/teams/${result.id}`);
    } else if (result.type === 'player') {
      navigate(`/players/${result.id}`);
    } else {
      navigate(`/leagues/${result.id}`);
    }
    setSearchTerm("");
  };

  return (
    <div className="search-container">
      <input
        type="text"
        placeholder="Search for a team, player or league..."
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
              <span className="result-type">
                ({result.national ? 'national team' : result.type})
              </span>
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