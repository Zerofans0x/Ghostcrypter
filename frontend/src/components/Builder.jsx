import React, { useState, useEffect, useRef } from 'react';
import { Play, Box, Upload, Download, AlertCircle, CheckCircle, Clock, FileText } from 'lucide-react';
import { useNavigate, useLocation } from 'react-router-dom';
import { useAppStore } from '../store/store';
import { useAuthStore } from '../store/auth';

const Builder = () => {
    const navigate = useNavigate();
    const location = useLocation();
    const { user, token } = useAuthStore();
    
    // State initialization (Removed TS types like File | null)
    const [config, setConfig] = useState({
        format: "exe",
        msi_install: false,
        bypasses: {
            amsi_bypass: true,
            etw_disable: true,
            smartscreen_bypass: true,
            chrome_bypass: true,
            uac_bypass: true,
            sleep_obfuscation: true,
        },
    });
    
    const [payload, setPayload] = useState(null);

    // Live state from store
    const status = useAppStore(s => s.status);
    const currentProgress = useAppStore(s => s.currentBuildProgress);
    const logs = useAppStore(s => s.logs);
    const downloadUrl = useAppStore(s => s.downloadUrl);
    const buildId = useAppStore(s => s.buildId); // Ensure buildId exists in store

    const isBusy = ["UPLOADING", "QUEUED", "BUILDING"].includes(status);
    const isComplete = status === "SUCCESS" || status === "success";// Backend returns uppercase enums
    const isFailed = status === "FAILED";

    // Auto-clear store on mount if coming from another build
    useEffect(() => {
        if (location.state?.reset && status !== "IDLE") {
            useAppStore.getState().resetBuildState();
        }
    }, [location, status]);

    // Handle format change → update msi_install flag
    const handleFormatChange = (e) => { // Removed TS type annotation
        const newFormat = e.target.value;
        const shouldMsiInstall = ["bat", "vbs", "ps1", "msi"].includes(newFormat);
        setConfig(prev => ({
            ...prev,
            format: newFormat,
            msi_install: shouldMsiInstall,
        }));
    };

    const handleToggleBypass = (key, value) => {
        setConfig(prev => ({
            ...prev,
            bypasses: { ...prev.bypasses, [key]: value },
        }));
    };

    const startJob = async () => {
        if (!payload) {
            alert("Please select a payload file first.");
            return;
        }

        // Reset previous state
        useAppStore.getState().resetBuildState();

        const finalConfig = {
            format: config.format,
            msi_install: config.msi_install,
            bypasses: config.bypasses,
        };

        await useAppStore.getState().startBuild(finalConfig, payload);
    };

    const getFormatFriendlyName = (format) => { // Removed TS type
        const map = {
            exe: "Standalone EXE (Encrypted)",
            dll: "DLL Library",
            msi: "MSI Silent Installer",
            bat: "Batch Launcher",
            vbs: "VBScript Wrapper",
            ps1: "PowerShell Script",
            js: "JavaScript (WScript)",
            hta: "HTML Application",
            iso: "Bootable ISO",
            apk: "Android APK",
        };
        return map[format] || format.toUpperCase();
    };

    const getExtension = (format) => { // Removed TS type
        const map = {
            exe: "exe",
            dll: "dll",
            msi: "msi",
            bat: "bat",
            vbs: "vbs",
            ps1: "ps1",
            js: "js",
            hta: "hta",
            iso: "iso",
            apk: "apk",
        };
        return map[format] || format;
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900 text-gray-100 p-6 font-sans">
            <div className="max-w-5xl mx-auto">
                {/* Header */}
                <div className="mb-8 flex items-center justify-between">
                    <div className="flex items-center gap-3">
                        <Box className="w-8 h-8 text-emerald-400" />
                        <div>
                            <h1 className="text-3xl font-bold text-emerald-400">GhostCrypter Builder</h1>
                            <p className="text-gray-400 text-sm">Protect your payloads with military-grade encryption</p>
                        </div>
                    </div>
                    <div className="text-right">
                        <p className="text-sm text-gray-400">Logged in as</p>
                        <p className="font-semibold">{user?.username || "Unknown User"}</p>
                    </div>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                    {/* Left Panel: Upload & Config */}
                    <div className="space-y-6">
                        {/* Step 1: Upload */}
                        <div className="bg-gray-800 rounded-xl p-6 border border-gray-700 shadow-lg">
                            <h2 className="text-lg font-semibold mb-4 flex items-center gap-2">
                                <Upload className="w-5 h-5" /> 1. Upload Payload
                            </h2>
                            {
                                payload ? (
                                    <div className="bg-gray-700 rounded-lg p-4 flex items-center justify-between">
                                        <div className="flex-1">
                                            <p className="text-sm font-mono break-all">{payload.name}</p>
                                            <p className="text-xs text-gray-400 mt-1">
                                                {(payload.size / 1024 / 1024).toFixed(2)} MB
                                            </p>
                                        </div>
                                        <button
                                            onClick={() => setPayload(null)}
                                            className="text-red-400 hover:text-red-300 text-sm"
                                        >
                                            Remove
                                        </button>
                                    </div>
                                ) : (
                                    <div
                                        className="border-2 border-dashed border-gray-600 rounded-lg p-10 text-center hover:border-emerald-400 hover:bg-gray-750 transition cursor-pointer"
                                        onDragOver={(e) => e.preventDefault()}
                                        onDrop={(e) => {
                                            e.preventDefault();
                                            const file = e.dataTransfer.files[0];
                                            if (file) setPayload(file);
                                        }}
                                    >
                                        <label className="cursor-pointer">
                                            <input
                                                type="file"
                                                className="hidden"
                                                onChange={(e) => e.target.files?.[0] && setPayload(e.target.files[0])}
                                                accept=".exe,.dll,.sys,.msi,.bat,.ps1,.vbs,.js,.hta,.iso,.apk,.bin,.raw"
                                            />
                                            <Upload className="w-12 h-12 mx-auto text-gray-400 mb-3" />
                                            <p className="text-gray-300 font-medium">Drag & Drop or Click to Browse</p>
                                            <p className="text-xs text-gray-500 mt-2">
                                                Supported: EXE, DLL, MSI, Scripts, Shellcode
                                            </p>
                                        </label>
                                    </div>
                                )
                            }
                        </div>

                        {/* Step 2: Configuration */}
                        <div className="bg-gray-800 rounded-xl p-6 border border-gray-700 shadow-lg">
                            <h2 className="text-lg font-semibold mb-4 flex items-center gap-2">
                                <FileText className="w-5 h-5" /> 2. Configuration
                            </h2>

                            {/* Format Selection */}
                            <div className="mb-6">
                                <label className="block text-sm text-gray-400 mb-2">Output Format</label>
                                <select
                                    className="w-full p-3 bg-gray-700 rounded-lg border border-gray-600 focus:border-emerald-400 focus:outline-none text-sm"
                                    value={config.format}
                                    onChange={handleFormatChange}
                                    disabled={isBusy}
                                >
                                    <optgroup label="Encrypted & Executable">
                                        <option value="exe">EXE – Standalone (Recommended)</option>
                                        <option value="dll">DLL – For DLL Injection</option>
                                    </optgroup>
                                    <optgroup label="Script Launchers">
                                        <option value="bat">BAT – Batch Launcher</option>
                                        <option value="vbs">VBS – VBScript Wrapper</option>
                                        <option value="ps1">PS1 – PowerShell Script</option>
                                        <option value="js">JS – WScript/Host</option>
                                        <option value="hta">HTA – HTML Application</option>
                                    </optgroup>
                                    <optgroup label="Special Formats">
                                        <option value="msi">MSI – Silent Installer</option>
                                        <option value="iso">ISO – Bootable Image</option>
                                        <option value="apk">APK – Android Package</option>
                                    </optgroup>
                                </select>
                                <p className="text-xs text-gray-500 mt-2">
                                    {config.format === "exe"
                                        ? "✅ Encrypted with AES-256, self-cleaning loader"
                                        : "⚠️ Uses Base64 encoding (lighter, but easier to inspect)"}
                                </p>
                            </div>

                            {/* Bypasses Grid */}
                            <div className="mb-4">
                                <label className="block text-sm text-gray-400 mb-2">Security Bypasses</label>
                                <div className="grid grid-cols-1 gap-3">
                                    {[
                                        { key: "amsi_bypass", label: "AMSI Bypass", desc: "Disable Antimalware Scan Interface" },
                                        { key: "etw_disable", label: "ETW Disable", desc: "Disable Event Tracing for Windows" },
                                        { key: "smartscreen_bypass", label: "SmartScreen Bypass", desc: "Reduce Windows reputation checks" },
                                        { key: "chrome_bypass", label: "Chrome/Edge Bypass", desc: "Hide from browser sandbox detection" },
                                        { key: "uac_bypass", label: "UAC Bypass", desc: "Elevate to administrator" },
                                        { key: "sleep_obfuscation", label: "Sleep Obfuscation", desc: "Randomize sleep intervals" },
                                    ].map((item) => (
                                        <label key={item.key} className="flex items-start gap-3 p-3 bg-gray-700 rounded-lg hover:bg-gray-650 transition cursor-pointer">
                                            <input
                                                type="checkbox"
                                                // Removed TS cast: item.key as keyof typeof config.bypasses
                                                checked={config.bypasses[item.key]}
                                                onChange={(e) => handleToggleBypass(item.key, e.target.checked)}
                                                disabled={isBusy}
                                                className="mt-1 w-5 h-5 rounded bg-gray-600 border-gray-500 text-emerald-400 focus:ring-emerald-400"
                                            />
                                            <div>
                                                <span className="text-sm font-medium">{item.label}</span>
                                                <p className="text-xs text-gray-500">{item.desc}</p>
                                            </div>
                                        </label>
                                    ))}
                                </div>
                            </div>
                        </div>

                        {/* Build Button */}
                        <button
                            onClick={startJob}
                            disabled={!payload || isBusy}
                            className="w-full bg-emerald-500 hover:bg-emerald-400 disabled:bg-gray-600 disabled:cursor-not-allowed text-gray-900 font-bold py-4 px-6 rounded-lg flex items-center justify-center gap-2 transition-all shadow-lg hover:shadow-emerald-400/20"
                        >
                            <Play className="w-5 h-5" />
                            {isBusy ? "Building..." : "Build Artifact"}
                        </button>
                    </div>

                    {/* Right Panel: Progress & Results */}
                    <div className="space-y-6">
                        {/* Status Card */}
                        <div className={`rounded-xl p-6 border shadow-lg ${
                            isComplete
                                ? "bg-emerald-900/20 border-emerald-600"
                                : isFailed
                                ? "bg-red-900/20 border-red-600"
                                : "bg-gray-800 border-gray-700"
                        }`}>
                            <h2 className="text-lg font-semibold mb-4 flex items-center gap-2">
                                <Clock className="w-5 h-5" /> 3. Build Progress
                            </h2>

                            {status === "IDLE" && (
                                <div className="text-center py-12">
                                    <Box className="w-16 h-16 mx-auto text-gray-600 mb-4" />
                                    <p className="text-gray-400">Ready to build. Select a payload above.</p>
                                </div>
                            )}

                            {isBusy && (
                                <div>
                                    <div className="flex justify-between mb-2">
                                        <span className="font-mono text-sm text-emerald-400 uppercase">{status}</span>
                                        <span className="font-mono text-sm">{currentProgress}%</span>
                                    </div>
                                    <div className="w-full bg-gray-700 rounded-full h-4 overflow-hidden">
                                        <div
                                            className="bg-gradient-to-r from-emerald-500 to-emerald-400 h-4 rounded-full transition-all duration-300"
                                            style={{ width: `${currentProgress}%` }}
                                        ></div>
                                    </div>
                                    <div className="mt-4 font-mono text-xs text-gray-400 h-32 overflow-y-auto">
                                        {logs || "Initializing Rust engine..."}
                                    </div>
                                </div>
                            )}

                            {isComplete && downloadUrl && (
                                <div className="text-center py-6">
                                    <CheckCircle className="w-16 h-16 mx-auto text-emerald-400 mb-4" />
                                    <p className="text-lg font-semibold text-emerald-400 mb-2">Build Complete!</p>
                                    <p className="text-sm text-gray-400 mb-6">Your artifact is ready for download</p>
                                    <a
                                        href={downloadUrl}
                                        className="inline-flex items-center gap-2 bg-emerald-500 hover:bg-emerald-400 text-gray-900 font-bold py-3 px-8 rounded-lg transition shadow-lg hover:shadow-emerald-400/20"
                                        download={`ghost_protected_${buildId}.${getExtension(config.format)}`}
                                    >
                                        <Download className="w-5 h-5" /> Download Artifact
                                    </a>
                                    <p className="text-xs text-gray-500 mt-4">
                                        File will be available for 24 hours after build
                                    </p>
                                </div>
                            )}

                            {isFailed && (
                                <div className="text-center py-6">
                                    <AlertCircle className="w-16 h-16 mx-auto text-red-400 mb-4" />
                                    <p className="text-lg font-semibold text-red-400 mb-2">Build Failed</p>
                                    <p className="text-sm text-gray-400 font-mono break-words">
                                        {logs || "Unknown error occurred"}
                                    </p>
                                    <button
                                        onClick={() => useAppStore.getState().resetBuildState()}
                                        className="mt-4 text-emerald-400 hover:text-emerald-300 text-sm underline"
                                    >
                                        Try Again
                                    </button>
                                </div>
                            )}
                        </div>

                        {/* Build Info */}
                        <div className="bg-gray-800 rounded-xl p-6 border border-gray-700 shadow-lg">
                            <h3 className="text-sm font-semibold text-gray-400 mb-3">Build Information</h3>
                            <div className="space-y-2 text-sm font-mono">
                                <div className="flex justify-between">
                                    <span className="text-gray-500">Payload Size:</span>
                                    <span>{payload ? `${(payload.size / 1024 / 1024).toFixed(2)} MB` : "—"}</span>
                                </div>
                                <div className="flex justify-between">
                                    <span className="text-gray-500">Format:</span>
                                    <span className="text-emerald-400">{getFormatFriendlyName(config.format)}</span>
                                </div>
                                <div className="flex justify-between">
                                    <span className="text-gray-500">Bypasses:</span>
                                    <span>{Object.values(config.bypasses).filter((v) => v).length} active</span>
                                </div>
                                <div className="flex justify-between">
                                    <span className="text-gray-500">Encryption:</span>
                                    <span>{config.format === "exe" ? "AES-256-CBC" : "Base64"}</span>
                                </div>
                            </div>
                        </div>

                        {/* Quick Stats */}
                        <div className="bg-gradient-to-r from-gray-800 to-gray-750 rounded-xl p-6 border border-gray-700 shadow-lg">
                            <h3 className="text-sm font-semibold text-gray-400 mb-3">Platform Stats</h3>
                            <div className="grid grid-cols-2 gap-4 text-center">
                                <div>
                                    <p className="text-2xl font-bold text-emerald-400">{config.format === "exe" ? "~380KB" : "~60KB"}</p>
                                    <p className="text-xs text-gray-500">Est. Output Size</p>
                                </div>
                                <div>
                                    <p className="text-2xl font-bold text-emerald-400">2-5s</p>
                                    <p className="text-xs text-gray-500">Avg. Build Time</p>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Builder;
