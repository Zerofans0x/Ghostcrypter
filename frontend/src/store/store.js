import { create } from 'zustand';
import axios from 'axios';

const API_URL = "http://localhost:8000/api/v1";

// Auth headers for all requests
const authHeaders = () => {
    const token = localStorage.getItem('token');
    return token ? { Authorization: `Bearer ${token}` } : {};
};

export const useAppStore = create((set, get) => ({
    // State
    user: null,
    token: localStorage.getItem('token') || null,
    builds: [],
    buildId: null,
    currentBuildProgress: 0,
    logs: "",
    status: "IDLE",
    downloadUrl: null,
    pollId: null,

    // Reset build state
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

    // Fetch build status (handles both case enums)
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

            // Stop polling on terminal states (both cases supported)
            const terminalStatus = ["SUCCESS", "success", "FAILED", "failed", "EXPIRED", "expired"];
            if (terminalStatus.includes(d.status)) {
                if (get().pollId) {
                    clearInterval(get().pollId);
                    set({ pollId: null });
                }
            }
            return d;
        } catch (err) {
            console.error("Status fetch failed", err);
            set({ logs: `Poll error: ${err.message}` });
        }
    },

    // Start a new build
    startBuild: async (configJson, file) => {
        get().resetBuildState();
        set({ 
            status: "UPLOADING", 
            currentBuildProgress: 0, 
            logs: "Uploading payload...", 
        });

        // Stage 1: Upload file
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
            set({ 
                status: "FAILED", 
                logs: `Upload failed: ${err.response?.data?.detail || err.message}`,
            });
            return null;
        }

        set({ logs: "Payload uploaded, queuing build..." });

        // Stage 2: Start build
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

        // Stage 3: Poll for completion
        const pollId = setInterval(() => {
            get().fetchBuildStatus(data.id);
        }, 2000);
        set({ pollId });

        return data;
    },

    // Login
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

    // Logout
    logout: () => {
        if (get().pollId) clearInterval(get().pollId);
        set({ 
            user: null, 
            token: null, 
            pollId: null, 
            status: "IDLE",
            buildId: null,
            currentBuildProgress: 0,
            logs: "",
            downloadUrl: null,
        });
        localStorage.removeItem('token');
    },

    // Get user builds
    fetchBuilds: async () => {
        try {
            const res = await axios.get(`${API_URL}/builds`, { headers: authHeaders() });
            set({ builds: res.data });
            return res.data;
        } catch (err) {
            console.error("Fetch builds failed", err);
        }
    },
}));
