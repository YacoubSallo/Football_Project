import { useStandings } from '../hooks/useStandings';
import { fetchLeagueStandings } from '../services/api';
import GroupedStandingsTable from './GroupedStandingsTable';

export default function LeagueTable({ leagueId }) {
  const { standingsGroups, loading, error } = useStandings(fetchLeagueStandings, leagueId);

  if (loading) {
    return <div className="table-loading">Loading standings...</div>;
  }

  if (error) {
    return <div className="table-error">An error occurred: {error}</div>;
  }

  return <GroupedStandingsTable standingsGroups={standingsGroups} />;
}