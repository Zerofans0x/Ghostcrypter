
import React, {useState} from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuthStore } from '../store/auth';

const Login = () => {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [error, setError] = useState("");
    const [busy, setBusy] = useState(false);
    const navigate = useNavigate();
    const login = useAuthStore(s => s.login);

    const submit = async (e) => {
        e.preventDefault();
        setBusy(true); setError("");
        try {
            await login(username, password);
            navigate("/builder");
        } catch (err) {
            setError(err.response?.data?.detail || "Login failed");
        } finally { setBusy(false); }
    };

    return (
        <div className="min-h-screen bg-ghost-900 flex items-center justify-center p-6">
            <form onSubmit={submit}
                className="w-full max-w-md bg-ghost-800 border border-ghost-700 rounded-xl p-8">
                <h2 className="text-2xl font-bold text-ghost-accent mb-1">Welcome back</h2>
                <p className="text-gray-400 text-sm mb-6">Sign in to your workspace.</p>

                {error && <div className="bg-red-900/40 border border-red-700 rounded p-3 text-sm mb-4">{error}</div>}

                <label className="block text-sm text-gray-400 mb-1">Username</label>
                <input value={username} onChange={e => setUsername(e.target.value)}
    className="w-full bg-ghost-900 border border-ghost-700 rounded p-3 mb-4 
               text-gray-100 focus:border-ghost-accent outline-none" />


                <label className="block text-sm text-gray-400 mb-1">Password</label>
                <input type="password" value={password} onChange={e => setPassword(e.target.value)}
                    className="w-full bg-ghost-900 border border-ghost-700 rounded p-3 mb-4 
               text-gray-100 focus:border-ghost-accent outline-none" />

                <button disabled={busy}
                    className="w-full bg-ghost-accent text-black font-bold py-3 rounded hover:bg-emerald-600 disabled:opacity-50">
                    {busy ? "Signing in…" : "Sign In"}
                </button>
                

                <p className="text-center text-gray-500 text-sm mt-4">
                    No account? <Link to="/register" className="text-ghost-accent">Register with a license key</Link>
                </p>
                <p className="text-center text-gray-500 text-sm mt-2">
    <Link to="/forgot-password" className="hover:text-ghost-accent transition">Forgot password?</Link>
</p>

            </form>
        </div>
    );
};

export default Login;
