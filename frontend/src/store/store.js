// import { create } from 'zustand';
// import axios from 'axios';

// const API_URL = "http://localhost:8000/api/v1";

// export const useAppStore = create((set, get) => ({
//     user: null,
//     token: localStorage.getItem('token') || null,
//     builds: [],
//     currentBuildProgress: 0,
//     logs: "",
    
//     login: (username, password) => {
//         set({ token: "mock_token_123" });
//     },
    
//     logout: () => {
//         set({ user: null, token: null });
//         localStorage.removeItem('token');
//     },

//     fetchBuildStatus: async (buildId) => {
//         const token = get().token;
//         try {
//             const res = await axios.get(`${API_URL}/build/${buildId}/status`, {
//                 headers: { Authorization: `Bearer ${token}` }
//             });
//             set({ 
//                 currentBuildProgress: res.data.progress, 
//                 logs: res.data.logs,
//                 builds: [res.data, ...get().builds]
//             });
//             return res.data;
//         } catch (err) {
//             console.error("Status fetch failed", err);
//         }
//     },

//     startBuild: async (configJson, fileName) => {
//         const token = get().token;
//         const res = await axios.post(`${API_URL}/build/start`, {
//             config_json: configJson,
//             payload_name: fileName
//         }, { headers: { Authorization: `Bearer ${token}` }});
        
//         set({ 
//             builds: [res.data, ...get().builds],
//             currentBuildProgress: 0
//         });
        
//         const poll = setInterval(() => {
//             get().fetchBuildStatus(res.data.id);
//         }, 2000);
//         res.data.pollId = poll;
//         return res.data;
//     },
    
//     checkBuildProgress: () => {
//         // Check if any build is 100% and clear interval
//     }
// }));


import { create } from 'zustand';
import axios from 'axios';

const API_URL = "http://localhost:8000/api/v1";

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
        set({ user: null, token: null, pollId: null });
        localStorage.removeItem('token');
    },

    fetchBuildStatus: async (buildId) => {
        try {
            const res = await axios.get(`${API_URL}/build/${buildId}/status`);
            const d = res.data;

            set({
                currentBuildProgress: d.progress,
                logs: d.logs,
                status: d.status,
                downloadUrl: d.download_url,
            });

            // Stop polling when terminal state is reached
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

        // Stage 1: upload the actual file
        let payloadInfo;
        try {
            const formData = new FormData();
            formData.append("file", file);
            const upRes = await axios.post(`${API_URL}/build/upload`, formData);
            payloadInfo = upRes.data;
        } catch (err) {
            set({ status: "FAILED", logs: `Upload failed: ${err.message}` });
            return;
        }

        set({ logs: "Payload uploaded, queuing build..." });

        // Stage 2: start the build
        const res = await axios.post(`${API_URL}/build/start`, {
            payload_s3_key: payloadInfo.payload_s3_key,
            payload_name: payloadInfo.filename,
            config_json: configJson,
        });

        set({
            builds: [res.data, ...get().builds],
            status: res.data.status,
        });

        // Stage 3: poll live progress
        const pollId = setInterval(() => {
            get().fetchBuildStatus(res.data.id);
        }, 2000);
        set({ pollId });

        return res.data;
    },
}));
