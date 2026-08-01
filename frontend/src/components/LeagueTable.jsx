import { useStandings } from '../hooks/useStandings';
import { fetchLeagueStandings } from '../services/api';
import StandingsTable from './StandingsTable';

export default function LeagueTable({ leagueId }) {
  const { standings, loading, error } = useStandings(fetchLeagueStandings, leagueId);

  if (loading) {
    return <div className="table-loading">Loading standings...</div>;
  }

  if (error) {
    return <div className="table-error">An error occurred: {error}</div>;
  }

  return <StandingsTable standings={standings} />;
}