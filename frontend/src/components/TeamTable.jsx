import { useStandings } from '../hooks/useStandings';
import { fetchStandings } from '../services/api';
import GroupedStandingsTable from './GroupedStandingsTable';

export default function TeamTable({ teamId }) {
  const parsedTeamId = parseInt(teamId, 10);
  const { standingsGroups, loading, error } = useStandings(fetchStandings, teamId);

  if (loading) {
    return <div className="table-loading">Loading standings...</div>;
  }

  if (error) {
    return <div className="table-error">An error occurred: {error}</div>;
  }

  return <GroupedStandingsTable standingsGroups={standingsGroups} highlightTeamId={parsedTeamId} />;
}