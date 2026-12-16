// frontend/src/store/store.js
import { create } from 'zustand';
import axios from 'axios';

const API_URL = "http://localhost:8000/api/v1";

const authHeaders = () => {
    const token = localStorage.getItem('token');
    return token ? { Authorization: `Bearer ${token}` } : {};
};

export const useAppStore = create((set, get) => ({
    user: null,
    token: localStorage.getItem('token') || null,
    builds: [],
    buildId: null,
    currentBuildProgress: 0,
    logs: "",
    status: "IDLE",
    downloadUrl: null,
    pollId: null,

    resetBuildState: () => {
        if (get().pollId) clearInterval(get().pollId);
        set({
            buildId: null,
            currentBuildProgress: 0,
            logs: "",
            status: "IDLE",
            downloadUrl: null,
            pollId: null,
        });
    },

    fetchBuildStatus: async (buildId) => {
        try {
            const res = await axios.get(`${API_URL}/build/${buildId}/status`, {
                headers: authHeaders(),
            });
            const d = res.data;

            set({
                currentBuildProgress: d.progress,
                logs: d.logs || "",
                status: d.status,
                downloadUrl: d.download_url,
                buildId: d.id,
            });

            const terminalStatus = ["success", "SUCCESS", "failed", "FAILED", "expired", "EXPIRED"];
            if (terminalStatus.includes(d.status)) {
                const pollId = get().pollId;
                if (pollId) clearInterval(pollId);
                set({ pollId: null });
            }
            return d;
        } catch (err) {
            console.error("Status fetch failed:", err);
            set({ logs: `Poll error: ${err.message}` });
        }
    },

    startBuild: async (configJson, file) => {
        get().resetBuildState();
        set({ status: "UPLOADING", currentBuildProgress: 0, logs: "Uploading payload..." });

        let payloadInfo;
        try {
            const formData = new FormData();
            formData.append("file", file);
            const upRes = await axios.post(`${API_URL}/build/upload`, formData, {
                headers: { ...authHeaders(), "Content-Type": "multipart/form-data" },
                onUploadProgress: (progressEvent) => {
                    const percent = Math.round((progressEvent.loaded * 100) / (progressEvent.total || 1));
                    set({ logs: `Uploading: ${percent}%`, currentBuildProgress: percent });
                }
            });
            payloadInfo = upRes.data;
        } catch (err) {
            set({ status: "FAILED", logs: `Upload failed: ${err.response?.data?.detail || err.message}` });
            return null;
        }

        set({ logs: "Payload uploaded, queuing build..." });

        const res = await axios.post(`${API_URL}/build/start`, {
            payload_s3_key: payloadInfo.payload_s3_key,
            payload_name: payloadInfo.filename,
            config_json: configJson,
        }, { headers: authHeaders() });

        const { data } = res;
        set({
            builds: [data, ...get().builds],
            status: data.status,
            buildId: data.id,
        });

        const pollId = setInterval(() => get().fetchBuildStatus(data.id), 2000);
        set({ pollId });

        return data;
    },

    login: async (username, password) => {
        try {
            const res = await axios.post(`${API_URL}/auth/login`, { username, password });
            localStorage.setItem('token', res.data.access_token);
            set({ token: res.data.access_token, user: res.data.user });
            return res.data;
        } catch (err) {
            console.error("Login failed", err);
            throw err;
        }
    },

    logout: () => {
        if (get().pollId) clearInterval(get().pollId);
        set({ 
            user: null, token: null, pollId: null, status: "IDLE",
            buildId: null, currentBuildProgress: 0, logs: "", downloadUrl: null,
        });
        localStorage.removeItem('token');
    },

    fetchBuilds: async () => {
        try {
            const res = await axios.get(`${API_URL}/build/`, { headers: authHeaders() });
            set({ builds: res.data });
            return res.data;
        } catch (err) {
            console.error("Fetch builds failed", err);
        }
    },
}));
