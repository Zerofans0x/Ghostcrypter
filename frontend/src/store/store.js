import { create } from 'zustand';
import axios from 'axios';

const API_URL = "http://localhost:8000/api/v1";

export const useAppStore = create((set, get) => ({
  user: null,
  token: localStorage.getItem('token') || null,
  builds: [],
  currentBuildProgress: 0,
  
  login: (username, password) => {
    // Simplified for demo - actual implementation uses form-data
    set({ token: "mock_token_123" }); 
  },
  
  logout: () => {
    set({ user: null, token: null });
    localStorage.removeItem('token');
  },

  fetchBuildStatus: async (buildId) => {
    const token = get().token;
    try {
      const res = await axios.get(`${API_URL}/build/${buildId}/status`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      set({ currentBuildProgress: res.data.progress, builds: [res.data, ...get().builds] });
      return res.data;
    } catch (err) {
      console.error("Status fetch failed", err);
    }
  },

  startBuild: async (configJson, fileName) => {
    const token = get().token;
    const res = await axios.post(`${API_URL}/build/start`, {
        config_json: configJson,
        payload_name: fileName
    }, { headers: { Authorization: `Bearer ${token}` }});
    // Initiate polling
    const poll = setInterval(() => {
      useAppStore.getState().fetchBuildStatus(res.data.id);
    }, 2000);
    res.data.pollId = poll;
    return res.data;
  }
}));
