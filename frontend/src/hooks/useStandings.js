import { useState, useEffect } from 'react';

export function useStandings(fetcher, id) {
  const [standingsGroups, setStandingsGroups] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const loadStandings = async () => {
      try {
        setLoading(true);
        setError(null);
        const data = await fetcher(id);

        if (data.standings && data.standings.length > 0) {
          // Return ALL groups, not just the first one - some competitions
          // (like the Euros) have several groups in the same response
          setStandingsGroups(data.standings);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    loadStandings();
  }, [id, fetcher]);

  return { standingsGroups, loading, error };
}