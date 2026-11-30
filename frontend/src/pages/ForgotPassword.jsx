import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';

const API_URL = "/api/v1";   // or "http://localhost:8000/api/v1" if no proxy yet

const ForgotPassword = () => {
    const [username, setUsername] = useState("");
    const [message, setMessage] = useState("");
    const [devToken, setDevToken] = useState(null);
    const [busy, setBusy] = useState(false);

    const submit = async (e) => {
        e.preventDefault();
        setBusy(true); setMessage(""); setDevToken(null);
        try {
            const res = await axios.post(`${API_URL}/auth/forgot-password`, { username });
            setMessage(res.data.detail);
            if (res.data.dev_token) setDevToken(res.data.dev_token);
        } catch (err) {
            setMessage(err.response?.data?.detail || "Request failed");
        } finally { setBusy(false); }
    };

    return (
        <div className="min-h-screen bg-ghost-900 flex items-center justify-center p-6">
            <form onSubmit={submit} className="w-full max-w-md bg-ghost-800 border border-ghost-700 rounded-xl p-8">
                <h2 className="text-2xl font-bold text-ghost-accent mb-1">Reset your password</h2>
                <p className="text-gray-400 text-sm mb-6">Enter your username and we'll issue a reset token.</p>

                {message && <div className="bg-ghost-900 border border-ghost-700 rounded p-3 text-sm mb-4 text-gray-300">{message}</div>}

                {devToken && (
                    <div className="bg-blue-900/40 border border-blue-700 rounded p-3 text-xs mb-4 break-all">
                        <p className="font-bold mb-1">Your reset token:</p>
                        <code className="text-blue-200">{devToken}</code>
                        <Link to={`/reset-password?token=${encodeURIComponent(devToken)}`}
                            className="block mt-2 text-ghost-accent underline">Continue to reset →</Link>
                    </div>
                )}

                <label className="block text-sm text-gray-400 mb-1">Username</label>
                <input value={username} onChange={e => setUsername(e.target.value)}
                    className="w-full bg-ghost-900 border border-ghost-700 rounded p-3 mb-4 
               text-gray-100 focus:border-ghost-accent outline-none" />

                <button disabled={busy}
                    className="w-full bg-ghost-accent text-black font-bold py-3 rounded hover:bg-emerald-600 disabled:opacity-50">
                    {busy ? "Issuing…" : "Request Reset Token"}
                </button>

                <p className="text-center text-gray-500 text-sm mt-4">
                    Remembered it? <Link to="/login" className="text-ghost-accent">Sign in</Link>
                </p>
            </form>
        </div>
    );
};

export default ForgotPassword;
