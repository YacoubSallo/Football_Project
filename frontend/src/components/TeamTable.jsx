import { useStandings } from '../hooks/useStandings';
import { fetchStandings } from '../services/api';
import StandingsTable from './StandingsTable';

export default function TeamTable({ teamId }) {
  const { standings, loading, error } = useStandings(fetchStandings, teamId);

  if (loading) {
    return <div className="table-loading">Loading standings...</div>;
  }

  if (error) {
    return <div className="table-error">An error occurred: {error}</div>;
  }

  return <StandingsTable standings={standings} highlightTeamId={parseInt(teamId, 10)} />;
}