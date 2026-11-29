import React, { useState } from 'react';
import { Settings, Play, Box, Upload } from 'lucide-react';
import { useAppStore } from '../store/store';

const Builder = () => {
  const [step, setStep] = useState(1);
  const [config, setConfig] = useState({
    protection_core: { amsi_bypass: true, etw_disable: true },
    capabilities: { uac_bypass: { enabled: true, method: "auto" } }
  });
  const [payload, setPayload] = useState(null);
  const [status, setStatus] = useState("IDLE");

  const startJob = () => {
    setStatus("QUEUED");
    useAppStore.getState().startBuild(config, payload?.name || "unknown.exe");
  };

  return (
    <div className="min-h-screen bg-ghost-900 text-gray-100 p-8 font-sans">
      <div className="max-w-4xl mx-auto bg-ghost-800 rounded-xl shadow-2xl p-6 border border-ghost-700">
        <h1 className="text-2xl font-bold text-ghost-accent mb-6 flex items-center gap-2">
          <Box className="w-6 h-6" /> Crypter Builder
        </h1>

        {/* Step 1: Upload */}
        <div className="mb-8">
          <h2 className="text-lg font-semibold mb-4">1. Upload Payload</h2>
          <div className="border-2 border-dashed border-ghost-700 rounded-lg p-10 text-center hover:bg-ghost-700 transition">
            <input 
              type="file" 
              className="hidden" 
              id="file-upload" 
              onChange={(e) => setPayload(e.target.files[0])}
            />
            <label htmlFor="file-upload" className="cursor-pointer">
              <Upload className="w-12 h-12 mx-auto text-gray-400 mb-2" />
              <p className="text-gray-400">Drag & Drop EXE, DLL or Shellcode</p>
              <p className="text-xs text-gray-500 mt-2">{payload?.name || "Waiting for file..."}</p>
            </label>
          </div>
        </div>

        {/* Step 2: Configuration */}
        <div className="mb-8">
          <h2 className="text-lg font-semibold mb-4">2. Configuration</h2>
          <div className="grid grid-cols-2 gap-4">
            <Toggle label="AMSI Bypass" checked={config.protection_core.amsi_bypass} 
              onChange={(v) => setConfig({...config, protection_core: {...config.protection_core, amsi_bypass: v}})} />
            <Toggle label="ETW Disable" checked={config.protection_core.etw_disable} 
              onChange={(v) => setConfig({...config, protection_core: {...config.protection_core, etw_disable: v}})} />
            <Toggle label="UAC Bypass" checked={config.capabilities.uac_bypass.enabled} 
              onChange={(v) => setConfig({...config, capabilities: {...config.capabilities, uac_bypass: {...config.capabilities.uac_bypass, enabled: v}}})} />
            <Toggle label="Sleep Obfuscation" checked={true} onChange={() => {}} />
          </div>
        </div>

        {/* Step 3: Progress */}
        {status !== "IDLE" && (
          <div className="mb-8 p-4 bg-ghost-900 rounded-lg border border-ghost-700">
            <div className="flex justify-between mb-2">
              <span className="font-mono">{status}</span>
              <span>{currentProgress}%</span>
            </div>
            <div className="w-full bg-ghost-800 rounded-full h-2.5">
              <div className="bg-ghost-accent h-2.5 rounded-full transition-all duration-500" style={{ width: `${currentProgress}%` }}></div>
            </div>
            <p className="text-xs text-gray-400 mt-2 font-mono">{logs || "Waiting for worker..."}</p>
          </div>
        )}

        <button 
          onClick={startJob}
          disabled={!payload}
          className="w-full bg-ghost-accent hover:bg-emerald-600 disabled:bg-gray-600 py-3 rounded font-bold text-black flex justify-center items-center gap-2"
        >
          <Play className="w-5 h-5" /> Build Artifact
        </button>
      </div>
    </div>
  );
};

const Toggle = ({ label, checked, onChange }) => (
  <div className="flex items-center justify-between p-3 bg-ghost-700 rounded cursor-pointer" onClick={() => onChange(!checked)}>
    <span className="text-sm">{label}</span>
    <div className={`w-10 h-5 rounded-full p-1 transition ${checked ? 'bg-ghost-accent' : 'bg-gray-600'}`}>
      <div className={`w-3 h-3 bg-white rounded-full transition ${checked ? 'translate-x-5' : ''}`} />
    </div>
  </div>
);

export default Builder;
