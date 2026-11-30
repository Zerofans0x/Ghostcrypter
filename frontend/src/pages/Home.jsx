import React from 'react';

import { Link } from 'react-router-dom';
import { Shield, Zap, Boxes, Play, ArrowRight } from 'lucide-react';

const features = [
    { icon: Shield, title: "Full Protection Core", desc: "AMSI, ETW, WLDP and SmartScreen evasion applied automatically on every build." },
    { icon: Zap, title: "Fresh Identity", desc: "Every build gets its own keys, layout and file identity. No reused fingerprints." },
    { icon: Boxes, title: "10+ Output Formats", desc: "EXE, MSI, BAT, VBS, PS1, JS, HTA, ISO — one payload, any delivery shape." },
];

const Home = () => (
    <div className="min-h-screen bg-ghost-900 text-gray-100">
        {/* Nav */}
        <nav className="flex justify-between items-center p-6 max-w-6xl mx-auto">
            <span className="text-xl font-bold text-ghost-accent">👻 GhostCrypter</span>
            <div className="flex gap-3">
                <Link to="/login" className="px-4 py-2 rounded hover:bg-ghost-700 transition">Sign In</Link>
                <Link to="/register" className="px-4 py-2 bg-ghost-accent text-black font-semibold rounded hover:bg-emerald-600 transition">Get Access</Link>
            </div>
        </nav>

        {/* Hero */}
        <section className="max-w-4xl mx-auto text-center pt-24 pb-16 px-6">
            <h1 className="text-5xl md:text-6xl font-extrabold leading-tight">
                Drop a payload.<br />
                <span className="text-ghost-accent">Press build.</span> Done.
            </h1>
            <p className="text-gray-400 mt-6 text-lg max-w-2xl mx-auto">
                One-click protection with a verified output every time.
                No checklists, no forgotten switches — the platform handles the rest.
            </p>
            <div className="mt-10 flex gap-4 justify-center">
                <Link to="/register"
                    className="px-8 py-3 bg-ghost-accent text-black font-bold rounded-lg hover:bg-emerald-600 inline-flex items-center gap-2 transition">
                    Start Building <ArrowRight size={18} />
                </Link>
                <Link to="/login"
                    className="px-8 py-3 border border-ghost-700 rounded-lg hover:bg-ghost-800 inline-flex items-center gap-2 transition">
                    <Play size={18} /> Sign In
                </Link>
            </div>
        </section>

        {/* Features */}
        <section className="max-w-5xl mx-auto grid md:grid-cols-3 gap-6 px-6 pb-24">
            {features.map((f, i) => (
                <div key={i} className="bg-ghost-800 border border-ghost-700 rounded-xl p-6 hover:border-ghost-accent transition">
                    <f.icon className="text-ghost-accent mb-4" size={32} />
                    <h3 className="font-bold text-lg mb-2">{f.title}</h3>
                    <p className="text-gray-400 text-sm">{f.desc}</p>
                </div>
            ))}
        </section>

        <footer className="text-center text-gray-600 text-sm pb-8">
            GhostCrypter © {new Date().getFullYear()} — Private by default.
        </footer>
    </div>
);

export default Home;
