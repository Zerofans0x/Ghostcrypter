import React, { useState, useMemo } from 'react';
import { Link, useNavigate, useSearchParams } from 'react-router-dom';
import axios from 'axios';

const API_URL = "/api/v1";

const ResetPassword = () => {
    const [searchParams] = useSearchParams();
    const tokenFromUrl = useMemo(() => searchParams.get("token") || "", [searchParams]);

    const [token, setToken] = useState(tokenFromUrl);
    const [newPassword, setNewPassword] = useState("");
    const [error, setError] = useState("");
    const [message, setMessage] = useState("");
    const [busy, setBusy] = useState(false);
    const navigate = useNavigate();

    const submit = async (e) => {
        e.preventDefault();
        setBusy(true); setError(""); setMessage("");
        try {
            const res = await axios.post(`${API_URL}/auth/reset-password`,
                { token, new_password: newPassword });
            setMessage(res.data.detail);
            setTimeout(() => navigate("/login"), 1500);
        } catch (err) {
            setError(err.response?.data?.detail || "Reset failed");
        } finally { setBusy(false); }
    };

    return (
        <div className="min-h-screen bg-ghost-900 flex items-center justify-center p-6">
            <form onSubmit={submit} className="w-full max-w-md bg-ghost-800 border border-ghost-700 rounded-xl p-8">
                <h2 className="text-2xl font-bold text-ghost-accent mb-1">Choose a new password</h2>
                <p className="text-gray-400 text-sm mb-6">Paste your reset token and set the new password.</p>

                {error && <div className="bg-red-900/40 border border-red-700 rounded p-3 text-sm mb-4">{error}</div>}
                {message && <div className="bg-emerald-900/40 border border-emerald-700 rounded p-3 text-sm mb-4">{message}</div>}

                {!tokenFromUrl && (
                    <>
                        <label className="block text-sm text-gray-400 mb-1">Reset Token</label>
                        <input value={token} onChange={e => setToken(e.target.value)}
                            className="w-full bg-ghost-900 border border-ghost-700 rounded p-3 mb-4 
               text-gray-100 focus:border-ghost-accent outline-none" />
                    </>
                )}

                <label className="block text-sm text-gray-400 mb-1">New Password (min 8 chars)</label>
                <input type="password" value={newPassword} onChange={e => setNewPassword(e.target.value)}
                    className="w-full bg-ghost-900 border border-ghost-700 rounded p-3 mb-6 
               text-gray-100 focus:border-ghost-accent outline-none" />

                <button disabled={busy || !token || newPassword.length < 8}
                    className="w-full bg-ghost-accent text-black font-bold py-3 rounded hover:bg-emerald-600 disabled:opacity-50">
                    {busy ? "Updating…" : "Update Password"}
                </button>

                <p className="text-center text-gray-500 text-sm mt-4">
                    <Link to="/login" className="text-ghost-accent">Back to sign in</Link>
                </p>
            </form>
        </div>
    );
};

export default ResetPassword;
