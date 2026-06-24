import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
});

export const login = (username: string, password: string) => {
  return api.post('/token', {
    username,
    password,
  }, {
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded'
    }
  });
};