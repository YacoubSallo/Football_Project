import { useState, useEffect } from 'react';
import {
  Radar,
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  ResponsiveContainer,
  Tooltip
} from 'recharts';
import { fetchPlayer } from '../services/api';
import './PlayerPage.css';

export default function PlayerPage({ playerId }) {
  const [player, setPlayer] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    setLoading(true);
    fetchPlayer(playerId)
      .then((data) => {
        setPlayer(data);
        setLoading(false);
      })
      .catch((error) => {
        console.error('Error fetching player data:', error);
        setLoading(false);
      });
  }, [playerId]);

  if (loading) {
    return <div className="player-status-msg">Loading player scouting report...</div>;
  }

  if (!player) {
    return <div className="player-status-msg">Could not load player data.</div>;
  }

  const seasonStats = player.season_stats || {};
  const totals = seasonStats.totals || {};
  const radarData = seasonStats.radar || [];
  const competitions = seasonStats.competitions || [];

  return (
    <div className="player-page-container">
      {/* Profile card */}
      <div className="player-header-card">
        <div className="player-identity">
          {player.photo_url && (
            <img src={player.photo_url} alt={player.name} className="player-avatar" />
          )}
          <div className="player-title-group">
            <h1>{player.name}</h1>
            <div className="player-badges">
              {player.position && <span className="badge badge-position">{player.position}</span>}
              {player.number && <span className="badge">#{player.number}</span>}
              {player.injured !== null && player.injured !== undefined && (
                <span className={`badge ${player.injured ? 'badge-injured' : 'badge-fit'}`}>
                  {player.injured ? 'Injured' : 'Fit'}
                </span>
              )}
            </div>

            <div className="player-bio-grid">
              {player.nationality && (
                <div className="player-bio-item">
                  <span>Nationality</span>
                  <strong>{player.nationality}</strong>
                </div>
              )}
              {player.age && (
                <div className="player-bio-item">
                  <span>Age</span>
                  <strong>{player.age} yrs</strong>
                </div>
              )}
              {player.height && (
                <div className="player-bio-item">
                  <span>Height</span>
                  <strong>{player.height} cm</strong>
                </div>
              )}
              {player.weight && (
                <div className="player-bio-item">
                  <span>Weight</span>
                  <strong>{player.weight} kg</strong>
                </div>
              )}
            </div>
          </div>
        </div>

        {seasonStats.rating && (
          <div className="player-rating-box">
            <div className="rating-value">{seasonStats.rating}</div>
            <span className="rating-label">Avg Season Rating</span>
          </div>
        )}
      </div>

      {/* STATS + SPIDER CHART */}
      <div className="player-analytics-grid">
        {/* Left card: Seasons total stats */}
        <div className="analytics-card">
          <h2>Season Totals (All Competitions)</h2>
          <p className="analytics-subtitle">
            Combined statistics across all tournaments in the current season
          </p>

          <div className="stats-summary-grid">
            <div className="stat-box">
              <div className="stat-number">{totals.appearances ?? 0}</div>
              <div className="stat-label">Appearances</div>
            </div>
            <div className="stat-box">
              <div className="stat-number">{totals.minutes ?? 0}</div>
              <div className="stat-label">Minutes Played</div>
            </div>

            {player.position === 'Goalkeeper' ? (
              <>
                <div className="stat-box">
                  <div className="stat-number">{totals.saves ?? 0}</div>
                  <div className="stat-label">Saves</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.goals_conceded ?? 0}</div>
                  <div className="stat-label">Goals Conceded</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">
                    {totals.saves + totals.goals_conceded > 0
                      ? `${Math.round((totals.saves / (totals.saves + totals.goals_conceded)) * 100)}%`
                      : '0%'}
                  </div>
                  <div className="stat-label">Save Percentage</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.passes_total ?? 0}</div>
                  <div className="stat-label">Total Passes</div>
                </div>
              </>
            ) : player.position === 'Defender' ? (
              <>
                <div className="stat-box">
                  <div className="stat-number">{totals.tackles_total ?? 0}</div>
                  <div className="stat-label">Tackles</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.interceptions ?? 0}</div>
                  <div className="stat-label">Interceptions</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.blocks ?? 0}</div>
                  <div className="stat-label">Blocks</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.duels_won ?? 0}/{totals.duels_total ?? 0}</div>
                  <div className="stat-label">Duels Won</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.passes_total ?? 0}</div>
                  <div className="stat-label">Total Passes</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.goals ?? 0} ({totals.assists ?? 0})</div>
                  <div className="stat-label">Goals (Assists)</div>
                </div>
              </>
            ) : (
              /* Midfielder & Attacker */
              <>
                <div className="stat-box">
                  <div className="stat-number">{totals.goals ?? 0}</div>
                  <div className="stat-label">Goals</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.assists ?? 0}</div>
                  <div className="stat-label">Assists</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.shots_on ?? 0}/{totals.shots_total ?? 0}</div>
                  <div className="stat-label">Shots on Target</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.passes_key ?? 0}</div>
                  <div className="stat-label">Key Passes</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.dribbles_success ?? 0}</div>
                  <div className="stat-label">Succ. Dribbles</div>
                </div>
                <div className="stat-box">
                  <div className="stat-number">{totals.duels_won ?? 0}</div>
                  <div className="stat-label">Duels Won</div>
                </div>
              </>
            )}

            <div className="stat-box">
              <div className="stat-number">{totals.yellow_cards ?? 0} / {totals.red_cards ?? 0}</div>
              <div className="stat-label">Yellow / Red Cards</div>
            </div>
          </div>

          {competitions.length > 0 && (
            <div>
              <span className="stat-label" style={{ display: 'block', marginBottom: '8px' }}>
                Included Competitions:
              </span>
              <div className="competitions-list">
                {competitions.map((comp, idx) => (
                  <span key={idx} className="comp-tag">{comp}</span>
                ))}
              </div>
            </div>
          )}
        </div>

        {/*  Recharts Spider / Radar Chart */}
        <div className="analytics-card">
          <h2>Attribute Radar ({player.position || 'Player'})</h2>
          <p className="analytics-subtitle">
            Normalized 0-100 performance index based on per-90 output
          </p>

          {radarData.length > 0 ? (
            <div className="radar-wrapper">
              <ResponsiveContainer width="100%" height="100%">
                <RadarChart cx="50%" cy="50%" outerRadius="75%" data={radarData}>
                  <PolarGrid stroke="#334155" />
                  <PolarAngleAxis
                    dataKey="metric"
                    tick={{ fill: '#e2e8f0', fontSize: 13, fontWeight: 600 }}
                  />
                  <PolarRadiusAxis
                    angle={30}
                    domain={[0, 100]}
                    tick={{ fill: '#64748b', fontSize: 10 }}
                    axisLine={false}
                  />
                  <Radar
                    name={player.name}
                    dataKey="value"
                    stroke="#38bdf8"
                    strokeWidth={2.5}
                    fill="#38bdf8"
                    fillOpacity={0.45}
                  />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: '#0f172a',
                      border: '1px solid #334155',
                      borderRadius: '8px',
                      color: '#f8fafc'
                    }}
                  />
                </RadarChart>
              </ResponsiveContainer>
            </div>
          ) : (
            <div className="player-status-msg">No radar data available for this player.</div>
          )}
        </div>
      </div>
    </div>
  );
}