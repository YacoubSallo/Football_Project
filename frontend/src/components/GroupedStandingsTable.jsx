import StandingsTable from './StandingsTable';
import './GroupedStandingsTable.css';

export default function GroupedStandingsTable({ standingsGroups, highlightTeamId }) {
  if (!standingsGroups || standingsGroups.length === 0) {
    return <div>No standings available.</div>;
  }

  return (
    <div className="grouped-standings">
      {standingsGroups.map((group, index) => {
        // Each row carries a 'group' field with a label like "Group A".
        // Falls back to a generic label just in case that field is missing
        // or named differently for some competition.
        const groupLabel = group[0]?.group || `Group ${index + 1}`;

        return (
          <div key={groupLabel} className="standings-group">
            <h3 className="standings-group-title">{groupLabel}</h3>
            <StandingsTable standings={group} highlightTeamId={highlightTeamId} />
          </div>
        );
      })}
    </div>
  );
}