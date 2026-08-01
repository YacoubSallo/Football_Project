import { useNavigate } from 'react-router-dom';
import './StandingsTable.css';

export default function StandingsTable({ standings, highlightTeamId }) {
  const navigate = useNavigate();

  if (!standings || standings.length === 0) {
    return <div>No standings available.</div>;
  }

  return (
    <div className="table-container">
      <table className="league-table">
        <thead>
          <tr>
            <th>#</th>
            <th className="team-col">Club</th>
            <th title="Played">P</th>
            <th title="Won">W</th>
            <th title="Drawn">D</th>
            <th title="Lost">L</th>
            <th title="Goal Difference">GD</th>
            <th title="Points">Pts</th>
          </tr>
        </thead>
        <tbody>
          {standings.map((row) => (
            <tr
              key={row.team.id}
              className={row.team.id === highlightTeamId ? 'highlight-row clickable-row' : 'clickable-row'}
              onClick={() => navigate(`/teams/${row.team.id}`)}
            >
              <td>{row.rank}</td>
              <td className="team-col">
                <img src={row.team.logo} alt={row.team.name} className="table-logo" />
                <span>{row.team.name}</span>
              </td>
              <td>{row.all.played}</td>
              <td>{row.all.win}</td>
              <td>{row.all.draw}</td>
              <td>{row.all.lose}</td>
              <td>{row.goalsDiff}</td>
              <td className="points-col">{row.points}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}