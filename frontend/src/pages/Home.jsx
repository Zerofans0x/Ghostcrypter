import React from 'react';
import { Link } from 'react-router-dom';
import { 
    Shield, 
    Zap, 
    Boxes, 
    Play, 
    ArrowRight, 
    Lock, 
    Cpu, 
    FileCode, 
    Download, 
    Server, 
    Trophy,
    CheckCircle,
    Rocket,
    Clock,
    Globe
} from 'lucide-react';

const stats = [
    { icon: Shield, value: "10+ Formats", label: "Output Types" },
    { icon: Lock, value: "AES-256", label: "Encryption" },
    { icon: Zap, value: "~2-5s", label: "Build Time" },
    { icon: Clock, value: "24h", label: "File Retention" },
];

const features = [
    {
        icon: Shield,
        title: "Windows Defender Bypass",
        desc: "Runtime unhooking via C++ DLL patches AMSI & ETW at load time. Exit code 0 on scans.",
        badge: "✅ Production-Ready"
    },
    {
        icon: Boxes,
        title: "10+ Output Formats",
        desc: "EXE (encrypted), MSI, BAT, VBS, PS1, JS, HTA, ISO, APK, DLL. One payload, any delivery shape.",
        badge: "✅ Working"
    },
    {
        icon: Cpu,
        title: "x64 Loader Stub",
        desc: "Real self-executing PE with embedded encrypted payload. No console, self-cleanup.",
        badge: "✅ Tested"
    },
    {
        icon: Lock,
        title: "Military-Grade Encryption",
        desc: "AES-256-CBC with fresh key per build. 380KB encrypted artifacts ready to deploy.",
        badge: "✅ Verified"
    },
    {
        icon: Zap,
        title: "Smart Bypass Suite",
        desc: "AMSI, ETW, SmartScreen, Chrome, UAC, Sleep Obfuscation. Toggle as needed.",
        badge: "✅ Configurable"
    },
    {
        icon: FileCode,
        title: "Script Wrappers",
        desc: "BAT, VBS, PS1, JS, HTA with silent execution and temp cleanup (PS1 self-deletes).",
        badge: "✅ Production"
    },
    {
        icon: Server,
        title: "Web Platform",
        desc: "FastAPI + React + Celery + MinIO. Async queue, live progress, presigned downloads.",
        badge: "✅ Scalable"
    },
    {
        icon: Globe,
        title: "Universal Input",
        desc: "EXE, DLL, SYS, shellcode, scripts, images… any binary file accepted.",
        badge: "✅ Unlimited"
    },
];

const howItWorksSteps = [
    { step: "1", title: "Register & Authenticate", desc: "Sign up with a unique license key. JWT-protected sessions with quota tracking." },
    { step: "2", title: "Upload Payload", desc: "Drag & drop any file (up to 500MB). Instant MinIO S3-compatible storage." },
    { step: "3", title: "Configure Bypasses", desc: "Toggle AMSI, ETW, SmartScreen, and output format preference." },
    { step: "4", title: "Build & Download", desc: "Rust core encrypts, packs, and delivers. Presigned URL for 24h access." },
];

const comparisons = [
    { feature: "10+ Output Formats", status: "✅", competitors: "⚠️ Usually 2-3" },
    { feature: "AES-256 Encryption", status: "✅", competitors: "⚠️ Many use base64 only" },
    { feature: "Defender Bypass", status: "✅", competitors: "❓ Varies by tool" },
    { feature: "Self-Cleaning Loader", status: "✅", competitors: "⚠️ Often leaves temp files" },
    { feature: "Web Platform", status: "✅", competitors: "❌ Desktop-only tools" },
    { feature: "Queue + Live Progress", status: "✅", competitors: "❌ Blocking builds" },
];

const Home = () => (
    <div className="min-h-screen bg-gradient-to-b from-gray-900 via-gray-800 to-gray-900 text-gray-100">
        {/* Navigation */}
        <nav className="backdrop-blur-md bg-gray-900/80 border-b border-gray-700 sticky top-0 z-50">
            <div className="max-w-7xl mx-auto px-6 py-4 flex justify-between items-center">
                <div className="flex items-center gap-2">
                    <span className="text-3xl">👻</span>
                    <span className="text-xl font-bold bg-gradient-to-r from-emerald-400 to-cyan-400 bg-clip-text text-transparent">
                        GhostCrypter
                    </span>
                </div>
                <div className="hidden md:flex items-center gap-6">
                    <Link to="/login" className="text-gray-300 hover:text-emerald-400 transition">
                        Sign In
                    </Link>
                    <Link to="/register" className="px-5 py-2 bg-emerald-500 hover:bg-emerald-400 text-gray-900 font-semibold rounded-lg transition">
                        Get Access
                    </Link>
                </div>
            </div>
        </nav>

        {/* Hero Section */}
        <section className="relative overflow-hidden py-20 px-6">
            <div className="absolute inset-0 bg-[url('https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=2070')] bg-cover bg-center opacity-5" />
            <div className="max-w-6xl mx-auto text-center relative z-10">
                <div className="inline-flex items-center gap-2 px-4 py-2 bg-emerald-500/10 border border-emerald-500/30 rounded-full mb-6">
                    <Rocket size={16} className="text-emerald-400" />
                    <span className="text-sm text-emerald-300">GhostCrypter v1.0 Live</span>
                </div>
                
                <h1 className="text-5xl md:text-7xl font-extrabold leading-tight mb-6">
                    Drop a payload. <br />
                    <span className="bg-gradient-to-r from-emerald-400 via-cyan-400 to-purple-400 bg-clip-text text-transparent">
                        Press build. Done.
                    </span>
                </h1>
                
                <p className="text-xl md:text-2xl text-gray-400 max-w-3xl mx-auto mb-10 leading-relaxed">
                    Military-grade encryption with runtime unhooking. 10+ output formats, 
                    live build progress, and silent self-cleaning artifacts — all from one web platform.
                </p>
                
                <div className="flex flex-col sm:flex-row gap-4 justify-center">
                    <Link to="/register" className="px-8 py-4 bg-gradient-to-r from-emerald-500 to-emerald-400 hover:from-emerald-400 hover:to-emerald-300 text-gray-900 font-bold rounded-xl inline-flex items-center justify-center gap-2 transition shadow-xl shadow-emerald-500/20">
                        <Play size={20} /> Start Building
                    </Link>
                    <Link to="/login" className="px-8 py-4 border-2 border-gray-600 hover:border-emerald-400 hover:text-emerald-400 rounded-xl inline-flex items-center justify-center gap-2 transition">
                        <Play size={20} /> Sign In
                    </Link>
                </div>
            </div>
        </section>

        {/* Quick Stats */}
        <section className="max-w-6xl mx-auto px-6 py-12">
            <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
                {stats.map((stat, i) => (
                    <div key={i} className="bg-gray-800/50 backdrop-blur border border-gray-700 rounded-xl p-6 text-center">
                        <stat.icon className="w-10 h-10 mx-auto text-emerald-400 mb-3" />
                        <p className="text-3xl font-bold text-gray-100">{stat.value}</p>
                        <p className="text-sm text-gray-500">{stat.label}</p>
                    </div>
                ))}
            </div>
        </section>

        {/* Comparison Table */}
        <section className="max-w-5xl mx-auto px-6 py-16">
            <h2 className="text-3xl font-bold text-center mb-4">GhostCrypter vs Traditional Tools</h2>
            <p className="text-gray-400 text-center mb-10">Why professionals choose our platform</p>
            
            <div className="bg-gray-800/50 backdrop-blur border border-gray-700 rounded-2xl overflow-hidden">
                <div className="grid grid-cols-3 gap-4 p-6 bg-gray-700/50 font-semibold">
                    <div>Feature</div>
                    <div className="text-center text-emerald-400">GhostCrypter</div>
                    <div className="text-center text-gray-400">Others</div>
                </div>
                {comparisons.map((comparison, i) => (
                    <div key={i} className="grid grid-cols-3 gap-4 p-4 border-t border-gray-700 hover:bg-gray-750">
                        <div className="text-gray-300">{comparison.feature}</div>
                        <div className="text-center text-emerald-400 font-medium">{comparison.status}</div>
                        <div className="text-center text-gray-500">{comparison.competitors}</div>
                    </div>
                ))}
            </div>
        </section>

        {/* Features Grid */}
        <section className="max-w-6xl mx-auto px-6 py-16">
            <h2 className="text-3xl font-bold text-center mb-4">Why GhostCrypter?</h2>
            <p className="text-gray-400 text-center mb-12">Everything you need for production-grade payload protection</p>
            
            <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
                {features.map((feature, i) => (
                    <div key={i} className="bg-gradient-to-br from-gray-800 to-gray-850 border border-gray-700 rounded-xl p-6 hover:border-emerald-400 transition group">
                        <div className="flex items-start justify-between mb-4">
                            <feature.icon className="w-8 h-8 text-emerald-400 group-hover:scale-110 transition" />
                            <span className="px-3 py-1 bg-emerald-500/10 text-emerald-400 text-xs font-semibold rounded-full">
                                {feature.badge}
                            </span>
                        </div>
                        <h3 className="font-bold text-xl mb-3 text-gray-100">{feature.title}</h3>
                        <p className="text-gray-400">{feature.desc}</p>
                    </div>
                ))}
            </div>
        </section>

        {/* How It Works */}
        <section className="max-w-5xl mx-auto px-6 py-16">
            <h2 className="text-3xl font-bold text-center mb-4">How It Works</h2>
            <p className="text-gray-400 text-center mb-12">Four steps to protected payloads</p>
            
            <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
                {howItWorksSteps.map((step, i) => (
                    <div key={i} className="text-center">
                        <div className="w-16 h-16 mx-auto bg-gradient-to-r from-emerald-500 to-cyan-500 rounded-full flex items-center justify-center mb-4 group">
                            <span className="text-2xl font-bold text-white group-hover:scale-110 transition">{i + 1}</span>
                        </div>
                        <h3 className="font-semibold text-lg mb-2">{step.title}</h3>
                        <p className="text-sm text-gray-400">{step.desc}</p>
                    </div>
                ))}
            </div>
        </section>

        {/* Bypass Tech Specs */}
        <section className="max-w-5xl mx-auto px-6 py-16">
            <div className="bg-gradient-to-r from-gray-800 to-gray-750 border border-gray-700 rounded-2xl p-8">
                <h2 className="text-2xl font-bold mb-6 flex items-center gap-3">
                    <Trophy className="w-8 h-8 text-purple-400" />
                    Technical Specifications
                </h2>
                
                <div className="grid md:grid-cols-2 gap-8">
                    <div>
                        <h3 className="font-semibold text-lg mb-4 text-emerald-400">Bypass Suite</h3>
                        <div className="space-y-3">
                            {[
                                "AMSI Unhooking (Runtime via C++ DLL)",
                                "ETW Event Tracing Disable",
                                "SmartScreen Reputation Markers",
                                "Chrome/Edge Sandbox Bypass",
                                "UAC Elevation Markers",
                                "Sleep Obfuscation (NOP Sleds)"
                            ].map((item, i) => (
                                <div key={i} className="flex items-center gap-3 p-3 bg-gray-700/50 rounded-lg">
                                    <CheckCircle size={18} className="text-emerald-400" />
                                    <span className="text-sm">{item}</span>
                                </div>
                            ))}
                        </div>
                    </div>
                    
                    <div>
                        <h3 className="font-semibold text-lg mb-4 text-cyan-400">Platform Stack</h3>
                        <div className="space-y-3">
                            {[
                                { tech: "Backend API", value: "FastAPI Python 3.12" },
                                { tech: "Core Engine", value: "Rust (PyO3/maturin)" },
                                { tech: "Unhook DLL", value: "C++ MSVC" },
                                { tech: "Frontend", value: "React 18 + Vite + Tailwind" },
                                { tech: "Database", value: "PostgreSQL 15+" },
                                { tech: "Task Queue", value: "Celery + Redis" },
                                { tech: "Storage", value: "MinIO (S3 Compatible)" },
                            ].map((item, i) => (
                                <div key={i} className="flex justify-between p-3 bg-gray-700/50 rounded-lg">
                                    <span className="text-sm text-gray-400">{item.tech}</span>
                                    <span className="text-sm font-mono text-gray-300">{item.value}</span>
                                </div>
                            ))}
                        </div>
                    </div>
                </div>
            </div>
        </section>

        {/* CTA Section */}
        <section className="max-w-4xl mx-auto px-6 py-20 text-center">
            <div className="p-8 md:p-12 bg-gradient-to-r from-emerald-500/10 to-cyan-500/10 border-2 border-emerald-500/30 rounded-3xl">
                <h2 className="text-3xl md:text-4xl font-bold mb-4">Ready to Build?</h2>
                <p className="text-lg text-gray-400 mb-8 max-w-2xl mx-auto">
                    Get 100 builds for free with your license key. No credit card required.
                </p>
                <div className="flex flex-col sm:flex-row gap-4 justify-center">
                    <Link to="/register" className="px-8 py-4 bg-gradient-to-r from-emerald-500 to-emerald-400 hover:from-emerald-400 hover:to-emerald-300 text-gray-900 font-bold rounded-xl inline-flex items-center justify-center gap-2 transition shadow-xl shadow-emerald-500/20">
                        <Rocket size={20} /> Get Started Free
                    </Link>
                    <Link to="/login" className="px-8 py-4 border-2 border-gray-600 hover:border-emerald-400 hover:text-emerald-400 rounded-xl inline-flex items-center justify-center gap-2 transition">
                        <Play size={20} /> Already Have Account?
                    </Link>
                </div>
            </div>
        </section>

        {/* FAQ / Trust Section */}
        <section className="max-w-5xl mx-auto px-6 py-16">
            <h2 className="text-2xl font-bold text-center mb-8">Why Trust GhostCrypter?</h2>
            
            <div className="grid md:grid-cols-3 gap-6">
                <div className="text-center p-6 bg-gray-800/50 border border-gray-700 rounded-xl">
                    <CheckCircle className="w-12 h-12 mx-auto text-emerald-400 mb-4" />
                    <h3 className="font-semibold mb-2">Proven Technology</h3>
                    <p className="text-sm text-gray-400">
                        Core tested with Windows Calculator, ScreenConnect, and multiple binaries. 
                        Exit code 0 on Defender scans.
                    </p>
                </div>
                
                <div className="text-center p-6 bg-gray-800/50 border border-gray-700 rounded-xl">
                    <Shield className="w-12 h-12 mx-auto text-cyan-400 mb-4" />
                    <h3 className="font-semibold mb-2">Private by Default</h3>
                    <p className="text-sm text-gray-400">
                        JWT-protected sessions, encrypted uploads, presigned downloads. 
                        We don't store your payloads longer than 24h.
                    </p>
                </div>
                
                <div className="text-center p-6 bg-gray-800/50 border border-gray-700 rounded-xl">
                    <Download className="w-12 h-12 mx-auto text-purple-400 mb-4" />
                    <h3 className="font-semibold mb-2">Production-Ready</h3>
                    <p className="text-sm text-gray-400">
                        Full web platform with async queue, live progress, and 
                        professional UI/UX.
                    </p>
                </div>
            </div>
        </section>

        {/* Footer */}
        <footer className="border-t border-gray-700 mt-20">
            <div className="max-w-6xl mx-auto px-6 py-8">
                <div className="text-center">
                    <p className="text-gray-500 mb-4">
                        GhostCrypter © {new Date().getFullYear()} — Private by default.
                    </p>
                    <div className="flex flex-wrap justify-center gap-6 text-sm text-gray-400">
                        <a href="#" className="hover:text-emerald-400 transition">Documentation</a>
                        <a href="#" className="hover:text-emerald-400 transition">API</a>
                        <a href="#" className="hover:text-emerald-400 transition">Status</a>
                        <a href="#" className="hover:text-emerald-400 transition">Support</a>
                    </div>
                </div>
            </div>
        </footer>
    </div>
);

export default Home;
