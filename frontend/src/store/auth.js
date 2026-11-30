import { create } from 'zustand';
import axios from 'axios';

const API_URL = "http://localhost:8000/api/v1";

export const useAuthStore = create((set, get) => ({
    user: null,
    token: localStorage.getItem('token') || null,
    loading: true,

    init: async () => {
        const token = get().token;
        if (!token) { set({ loading: false }); return; }
        try {
            const res = await axios.get(`${API_URL}/auth/me`, {
                headers: { Authorization: `Bearer ${token}` }
            });
            set({ user: res.data, loading: false });
        } catch {
            localStorage.removeItem('token');
            set({ token: null, user: null, loading: false });
        }
    },

    login: async (username, password) => {
        const res = await axios.post(`${API_URL}/auth/login`, { username, password });
        localStorage.setItem('token', res.data.access_token);
        set({ token: res.data.access_token, user: res.data.user });
        return res.data.user;
    },

    register: async (username, email, password, license_key) => {
        const res = await axios.post(`${API_URL}/auth/register`,
            { username, email, password, license_key });
        localStorage.setItem('token', res.data.access_token);
        set({ token: res.data.access_token, user: res.data.user });
        return res.data.user;
    },

    logout: () => {
        localStorage.removeItem('token');
        set({ token: null, user: null });
    },
}));
