

import { create } from 'zustand';
import axios from 'axios';

const API_URL = "http://localhost:8000/api/v1";

// Every build/api request carries the stored auth token
const authHeaders = () => {
    const token = localStorage.getItem('token');
    return token ? { Authorization: `Bearer ${token}` } : {};
};

export const useAppStore = create((set, get) => ({
    user: null,
    token: localStorage.getItem('token') || null,
    builds: [],
    currentBuildProgress: 0,
    logs: "",
    status: "IDLE",
    downloadUrl: null,
    pollId: null,

    login: (username, password) => {
        set({ token: "mock_token_123" });
    },

    logout: () => {
        if (get().pollId) clearInterval(get().pollId);
        set({ user: null, token: null, pollId: null, status: "IDLE" });
        localStorage.removeItem('token');
    },

    fetchBuildStatus: async (buildId) => {
        try {
            const res = await axios.get(`${API_URL}/build/${buildId}/status`, {
                headers: authHeaders(),
            });
            const d = res.data;

            set({
                currentBuildProgress: d.progress,
                logs: d.logs,
                status: d.status,
                downloadUrl: d.download_url,
            });

            if (["success", "failed", "expired"].includes(d.status)) {
                if (get().pollId) {
                    clearInterval(get().pollId);
                    set({ pollId: null });
                }
            }
            return d;
        } catch (err) {
            console.error("Status fetch failed", err);
        }
    },

    startBuild: async (configJson, file) => {
        set({ status: "UPLOADING", currentBuildProgress: 0, logs: "Uploading payload...", downloadUrl: null });

        // Stage 1: upload the file — WITH the token
        let payloadInfo;
        try {
            const formData = new FormData();
            formData.append("file", file);
            const upRes = await axios.post(`${API_URL}/build/upload`, formData, {
                headers: {
                    ...authHeaders(),
                    // let axios set the multipart boundary itself
                },
            });
            payloadInfo = upRes.data;
        } catch (err) {
            set({ status: "FAILED", logs: `Upload failed: ${err.response?.data?.detail || err.message}` });
            return;
        }

        set({ logs: "Payload uploaded, queuing build..." });

        // Stage 2: start the build — WITH the token
        const res = await axios.post(`${API_URL}/build/start`, {
            payload_s3_key: payloadInfo.payload_s3_key,
            payload_name: payloadInfo.filename,
            config_json: configJson,
        }, { headers: authHeaders() });

        set({
            builds: [res.data, ...get().builds],
            status: res.data.status,
        });

        // Stage 3: poll (already covered by fetchBuildStatus headers)
        const pollId = setInterval(() => {
            get().fetchBuildStatus(res.data.id);
        }, 2000);
        set({ pollId });

        return res.data;
    },
}));
