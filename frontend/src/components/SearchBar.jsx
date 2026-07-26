import { useState, useEffect } from 'react';
import './SearchBar.css';
import { fetchTeams, fetchPlayers } from '../services/api';

export default function SearchBar({ onTeamSelect, onPlayerSelect }) {
  const [searchTerm, setSearchTerm] = useState("");
  const [teams, setTeams] = useState([]); // State to hold the real team list
  const [players, setPlayers] = useState([]); // State to hold the real player list

  // useEffect runs once when the component mounts to fetch all teams and players
  useEffect(() => {
    async function loadSearchData() {
      try {
        const teamsData = await fetchTeams();
        setTeams(teamsData);
      } catch (error) {
        console.error("Failed to load teams:", error);
      }

      try {
        const playersData = await fetchPlayers();
        setPlayers(playersData);
      } catch (error) {
        console.error("Failed to load players:", error);
      }
    }
    loadSearchData();
  }, []);

  // Filter the real team list based on user input
  const filteredTeams = teams.filter((team) =>
    team.name.toLowerCase().startsWith(searchTerm.toLowerCase())
  );

  // Filter the real player list based on user input
  const filteredPlayers = players.filter((player) => {
    const playerName = player.name || player.player?.name || "";
    return playerName.toLowerCase().startsWith(searchTerm.toLowerCase());
  });

  const handleSelectTeam = (id) => {
    onTeamSelect(id);
    setSearchTerm("");
  };

  const handleSelectPlayer = (id) => {
    onPlayerSelect(id);
    setSearchTerm("");
  };

  const hasResults = filteredTeams.length > 0 || filteredPlayers.length > 0;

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
          {filteredTeams.length > 0 && (
            <li className="search-category-header" style={{ fontWeight: 'bold', padding: '5px 10px', color: '#888' }}>
              Teams
            </li>
          )}
          {filteredTeams.map((team) => (
            <li 
              key={`team-${team.team_id}`} 
              onClick={() => handleSelectTeam(team.team_id)}
            >
              {team.name}
            </li>
          ))}

          {filteredPlayers.length > 0 && (
            <li className="search-category-header" style={{ fontWeight: 'bold', padding: '5px 10px', color: '#888', marginTop: '5px' }}>
              Players
            </li>
          )}
          {filteredPlayers.map((playerObj) => {
            const player = playerObj.player || playerObj;
            return (
              <li 
                key={`player-${player.id}`} 
                onClick={() => handleSelectPlayer(player.id)}
              >
                {player.name}
              </li>
            );
          })}
          
          {!hasResults && (
            <li className="no-results">No results found...</li>
          )}
        </ul>
      )}
    </div>
  );
}