const BASE_URL = 'http://127.0.0.1:8000/api';

export async function fetchTeam(teamId) {
  const response = await fetch(`${BASE_URL}/team/${teamId}`);
  if (!response.ok) {
    throw new Error('Kunde inte hämta lagdata');
  }
  return response.json();
}

export async function fetchSquad(teamId) {
  const response = await fetch(`${BASE_URL}/squad/${teamId}`);
  if (!response.ok) {
    throw new Error('Kunde inte hämta truppdata');
  }
  return response.json();
}