import { useState, useEffect } from 'react';

export function useStandings(fetcher, id) {
  const [standings, setStandings] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const loadStandings = async () => {
      try {
        setLoading(true);
        setError(null);
        const data = await fetcher(id);

        if (data.standings && data.standings.length > 0) {
          setStandings(data.standings[0]);
        }
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    loadStandings();
  }, [id, fetcher]);

  return { standings, loading, error };
}