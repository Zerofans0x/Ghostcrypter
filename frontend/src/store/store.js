import { create } from 'zustand';
import axios from 'axios';

const API_URL = "http://localhost:8000/api/v1";

export const useAppStore = create((set, get) => ({
    user: null,
    token: localStorage.getItem('token') || null,
    builds: [],
    currentBuildProgress: 0,
    logs: "",
    
    login: (username, password) => {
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
            set({ 
                currentBuildProgress: res.data.progress, 
                logs: res.data.logs,
                builds: [res.data, ...get().builds]
            });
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
        
        set({ 
            builds: [res.data, ...get().builds],
            currentBuildProgress: 0
        });
        
        const poll = setInterval(() => {
            get().fetchBuildStatus(res.data.id);
        }, 2000);
        res.data.pollId = poll;
        return res.data;
    },
    
    checkBuildProgress: () => {
        // Check if any build is 100% and clear interval
    }
}));
