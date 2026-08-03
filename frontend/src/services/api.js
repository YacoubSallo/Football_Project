const BASE_URL = 'http://127.0.0.1:8000/api';

export async function fetchTeam(teamId) {
  const response = await fetch(`${BASE_URL}/team/${teamId}`);
  if (!response.ok) {
    throw new Error('Failed to fetch team data');
  }
  return response.json();
}

export async function fetchSquad(teamId) {
  const response = await fetch(`${BASE_URL}/squad/${teamId}`);
  if (!response.ok) {
    throw new Error('Failed to fetch squad data');
  }
  return response.json();
}

// Fetch all available teams for the SearchBar
export async function fetchTeams() {
  const response = await fetch(`${BASE_URL}/teams`);
  if (!response.ok) {
    throw new Error('Failed to fetch all teams');
  }
  return response.json();
}

export async function fetchPlayer(playerId) {
  const response = await fetch(`${BASE_URL}/player/${playerId}`);
  if (!response.ok) {
    throw new Error('Failed to fetch player data');
  }
  return response.json();
}

export async function fetchPlayers() {
  const response = await fetch(`${BASE_URL}/players`);
  if (!response.ok) {
    throw new Error('Failed to fetch all players');
  }
  return response.json();
}

// Fetch league standings
export async function fetchStandings(teamId) {
  const response = await fetch(`${BASE_URL}/standings/${teamId}`);
  if (!response.ok) {
    throw new Error('Failed to fetch league standings');
  }
  return response.json();
}

// Fetch team fixtures
export async function fetchFixtures(teamId) {
  const response = await fetch (`${BASE_URL}/fixtures/${teamId}`);
  if (!response.ok) {
    throw new Error('Failed to fetch fixtures data');
  }
  return response.json();
}

export async function fetchLeague(leagueId) {
  const response = await fetch(`${BASE_URL}/league/${leagueId}`);
  if (!response.ok) {
    throw new Error('Failed to fetch league data');
  }
  return response.json();
}

export async function fetchLeagues() {
  const response = await fetch(`${BASE_URL}/leagues`);
  if (!response.ok) {
    throw new Error('Failed to fetch all leagues');
  }
  return response.json();
}

export async function fetchLeagueTeams(leagueId) {
  const response = await fetch(`${BASE_URL}/league/${leagueId}/teams`);
  if (!response.ok) {
    throw new Error('Failed to fetch league teams');
  }
  return response.json();
}

export async function fetchLeagueStandings(leagueId) {
  const response = await fetch(`${BASE_URL}/league/${leagueId}/standings`);
  if (!response.ok) {
    throw new Error('Failed to fetch league standings');
  }
  return response.json();
}

export async function fetchLeagueTopScorers(leagueId) {
  const response = await fetch(`${BASE_URL}/leagues/${leagueId}/topscorers`);
  if (!response.ok) {
    throw new Error('Failed to fetch league top scorers');
  }
  return response.json();
}