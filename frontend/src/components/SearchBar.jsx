import { useState, useEffect } from 'react';
import './SearchBar.css';
import { fetchTeams } from '../services/api';

export default function SearchBar({ onTeamSelect }) {
  const [searchTerm, setSearchTerm] = useState("");
  const [teams, setTeams] = useState([]); // State to hold the real team list from the database

  // useEffect runs once when the component mounts to fetch all teams
  useEffect(() => {
    async function loadTeams() {
      try {
        const data = await fetchTeams();
        setTeams(data); // Save the fetched teams into state
      } catch (error) {
        console.error("Failed to load teams:", error);
      }
    }
    loadTeams();
  }, []);

  // Filter the real team list based on user input
  const filteredTeams = teams.filter((team) =>
    team.name.toLowerCase().startsWith(searchTerm.toLowerCase())
  );

  const handleSelectTeam = (id) => {
    onTeamSelect(id);
    setSearchTerm("");
  };

  return (
    <div className="search-container">
      <input
        type="text"
        placeholder="Search for a team..."
        className="search-input"
        value={searchTerm}
        onChange={(e) => setSearchTerm(e.target.value)}
      />
      
      {searchTerm.length > 0 && (
        <ul className="search-dropdown">
          {filteredTeams.map((team) => (
            <li 
              key={team.team_id} 
              onClick={() => handleSelectTeam(team.team_id)}
            >
              {team.name}
            </li>
          ))}
          
          {filteredTeams.length === 0 && (
            <li className="no-results">No teams found...</li>
          )}
        </ul>
      )}
    </div>
  );
}