import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuthStore } from '../store/auth';

const Register = () => {
    const [form, setForm] = useState({ username: "", email: "", password: "", license_key: "" });
    const [error, setError] = useState("");
    const [busy, setBusy] = useState(false);
    const navigate = useNavigate();
    const register = useAuthStore(s => s.register);

    const set = (k) => (e) => setForm({ ...form, [k]: e.target.value });

    const submit = async (e) => {
        e.preventDefault();
        setBusy(true); setError("");
        
        try {
            await register(form.username, form.email, form.password, form.license_key);
            navigate("/builder");
        } catch (err) {
            // Handle 422 validation errors properly
            let errorMsg = "Registration failed";
            
            if (err.response?.data) {
                const detail = err.response.data.detail;
                
                // FastAPI validation errors come as an array of objects
                if (Array.isArray(detail)) {
                    errorMsg = detail.map(e => e.msg).join(', ');
                } else if (typeof detail === 'string') {
                    errorMsg = detail;
                } else if (err.response.data.detail?.msg) {
                    errorMsg = err.response.data.detail.msg;
                }
            }
            
            setError(errorMsg);
            console.error("Registration error:", err.response?.data);
        } finally { 
            setBusy(false); 
        }
    };

    return (
        <div className="min-h-screen bg-ghost-900 flex items-center justify-center p-6">
            <form onSubmit={submit}
                className="w-full max-w-md bg-ghost-800 border border-ghost-700 rounded-xl p-8">
                <h2 className="text-2xl font-bold text-ghost-accent mb-1">Create your account</h2>
                <p className="text-gray-400 text-sm mb-6">Your license key is bound to this account — one use only.</p>

                {error && (
                    <div className="bg-red-900/40 border border-red-700 rounded p-3 text-sm mb-4">
                        {error}
                    </div>
                )}

                {[
                    ["username", "Username", "text"],
                    ["email", "Email", "email"],
                    ["password", "Password (min 8 chars)", "password"],
                    ["license_key", "License Key", "text"],
                ].map(([key, label, type]) => (
                    <div key={key} className="mb-4">
                        <label className="block text-sm text-gray-400 mb-1">{label}</label>
                        <input 
                            type={type} 
                            value={form[key]} 
                            onChange={set(key)}
                            required={key !== "license_key"}
                            className="w-full bg-ghost-900 border border-ghost-700 rounded p-3 mb-4 text-gray-100 focus:border-ghost-accent outline-none"/>
                    </div>
                ))}

                <button type="submit" disabled={busy}
                    className="w-full bg-ghost-accent text-black font-bold py-3 rounded hover:bg-emerald-600 disabled:opacity-50">
                    {busy ? "Creating…" : "Create Account"}
                </button>

                <p className="text-center text-gray-500 text-sm mt-4">
                    Have an account? <Link to="/login" className="text-ghost-accent">Sign in</Link>
                </p>
            </form>
        </div>
    );
};

export default Register;
