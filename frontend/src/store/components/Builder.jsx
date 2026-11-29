// import React, { useState } from 'react';
// import { Settings, Play, Box, Upload } from 'lucide-react';
// import { useAppStore } from '../store';

// const Builder = () => {
//   const [step, setStep] = useState(1);
//   const [config, setConfig] = useState({
//     protection_core: { amsi_bypass: true, etw_disable: true },
//     capabilities: { uac_bypass: { enabled: true, method: "auto" } }
//   });
//   const [payload, setPayload] = useState(null);
//   const [status, setStatus] = useState("IDLE");

//   const startJob = () => {
//     setStatus("QUEUED");
//     useAppStore.getState().startBuild(config, payload?.name || "unknown.exe");
//   };

//   return (
//     <div className="min-h-screen bg-ghost-900 text-gray-100 p-8 font-sans">
//       <div className="max-w-4xl mx-auto bg-ghost-800 rounded-xl shadow-2xl p-6 border border-ghost-700">
//         <h1 className="text-2xl font-bold text-ghost-accent mb-6 flex items-center gap-2">
//           <Box className="w-6 h-6" /> Crypter Builder
//         </h1>

//         {/* Step 1: Upload */}
//         <div className="mb-8">
//           <h2 className="text-lg font-semibold mb-4">1. Upload Payload</h2>
//           <div className="border-2 border-dashed border-ghost-700 rounded-lg p-10 text-center hover:bg-ghost-700 transition">
//             <input 
//               type="file" 
//               className="hidden" 
//               id="file-upload" 
//               onChange={(e) => setPayload(e.target.files[0])}
//             />
//             <label htmlFor="file-upload" className="cursor-pointer">
//               <Upload className="w-12 h-12 mx-auto text-gray-400 mb-2" />
//               <p className="text-gray-400">Drag & Drop EXE, DLL or Shellcode</p>
//               <p className="text-xs text-gray-500 mt-2">{payload?.name || "Waiting for file..."}</p>
//             </label>
//           </div>
//         </div>

//         {/* Step 2: Configuration */}
//         <div className="mb-8">
//           <h2 className="text-lg font-semibold mb-4">2. Configuration</h2>
//           <div className="grid grid-cols-2 gap-4">
//             <Toggle label="AMSI Bypass" checked={config.protection_core.amsi_bypass} 
//               onChange={(v) => setConfig({...config, protection_core: {...config.protection_core, amsi_bypass: v}})} />
//             <Toggle label="ETW Disable" checked={config.protection_core.etw_disable} 
//               onChange={(v) => setConfig({...config, protection_core: {...config.protection_core, etw_disable: v}})} />
//             <Toggle label="UAC Bypass" checked={config.capabilities.uac_bypass.enabled} 
//               onChange={(v) => setConfig({...config, capabilities: {...config.capabilities, uac_bypass: {...config.capabilities.uac_bypass, enabled: v}}})} />
//             <Toggle label="Sleep Obfuscation" checked={true} onChange={() => {}} />
//           </div>
//         </div>

//         {/* Step 3: Progress */}
//         {status !== "IDLE" && (
//           <div className="mb-8 p-4 bg-ghost-900 rounded-lg border border-ghost-700">
//             <div className="flex justify-between mb-2">
//               <span className="font-mono">{status}</span>
//               <span>{currentProgress}%</span>
//             </div>
//             <div className="w-full bg-ghost-800 rounded-full h-2.5">
//               <div className="bg-ghost-accent h-2.5 rounded-full transition-all duration-500" style={{ width: `${currentProgress}%` }}></div>
//             </div>
//             <p className="text-xs text-gray-400 mt-2 font-mono">{logs || "Waiting for worker..."}</p>
//           </div>
//         )}

//         <button 
//           onClick={startJob}
//           disabled={!payload}
//           className="w-full bg-ghost-accent hover:bg-emerald-600 disabled:bg-gray-600 py-3 rounded font-bold text-black flex justify-center items-center gap-2"
//         >
//           <Play className="w-5 h-5" /> Build Artifact
//         </button>
//       </div>
//     </div>
//   );
// };

// const Toggle = ({ label, checked, onChange }) => (
//   <div className="flex items-center justify-between p-3 bg-ghost-700 rounded cursor-pointer" onClick={() => onChange(!checked)}>
//     <span className="text-sm">{label}</span>
//     <div className={`w-10 h-5 rounded-full p-1 transition ${checked ? 'bg-ghost-accent' : 'bg-gray-600'}`}>
//       <div className={`w-3 h-3 bg-white rounded-full transition ${checked ? 'translate-x-5' : ''}`} />
//     </div>
//   </div>
// );

// export default Builder;
// a

import React, { useState } from 'react';
import { Settings, Play, Box, Upload } from 'lucide-react';
import { useAppStore } from '../store';

const Builder = ({ currentProgress, logs }) => {
    const [config, setConfig] = useState({
        bypasses: {
            amsi_bypass: true,
            etw_disable: true,
            smartscreen_bypass: true,
            chrome_bypass: true
        },
        capabilities: {
            uac_bypass: true,
            system_escalation: true
        },
        format: "exe",
        icon_path: null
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
                            <p className="text-gray-400">Drag & Drop: EXE, DLL, PDF, MSI, Shellcode</p>
                            <p className="text-xs text-gray-500 mt-2">{payload?.name || "Waiting for file..."}</p>
                        </label>
                    </div>
                </div>

                {/* Step 2: Configuration */}
                <div className="mb-8">
                    <h2 className="text-lg font-semibold mb-4">2. Configuration</h2>
                    
                    {/* Output Format */}
                    <div className="grid grid-cols-2 gap-4 mb-6">
                        <select
                            className="p-2 bg-ghost-700 rounded"
                            value={config.format}
                            onChange={(e) => setConfig({...config, format: e.target.value})}
                        >
                            <option value="exe">Standalone EXE</option>
                            <option value="msi">MSI Silent Install</option>
                            <option value="bat">BAT Launcher</option>
                            <option value="vbs">VBScript Wrapper</option>
                            <option value="ps1">PowerShell Script</option>
                            <option value="js">JavaScript (WScript)</option>
                            <option value="hta">HTML Application</option>
                            <option value="iso">Bootable ISO</option>
                            <option value="apk">Android APK</option>
                        </select>
                    </div>

                    {/* Bypasses Grid */}
                    <div className="grid grid-cols-2 gap-4">
                        <Toggle
                            label="AMSI Bypass"
                            checked={config.bypasses.amsi_bypass}
                            onChange={(v) => setConfig({...config, bypasses: {...config.bypasses, amsi_bypass: v}})}
                        />
                        <Toggle
                            label="ETW Disable"
                            checked={config.bypasses.etw_disable}
                            onChange={(v) => setConfig({...config, bypasses: {...config.bypasses, etw_disable: v}})}
                        />
                        <Toggle
                            label="SmartScreen Bypass"
                            checked={config.bypasses.smartscreen_bypass}
                            onChange={(v) => setConfig({...config, bypasses: {...config.bypasses, smartscreen_bypass: v}})}
                        />
                        <Toggle
                            label="Chrome/Edge Bypass"
                            checked={config.bypasses.chrome_bypass}
                            onChange={(v) => setConfig({...config, bypasses: {...config.bypasses, chrome_bypass: v}})}
                        />
                        <Toggle
                            label="UAC Bypass"
                            checked={config.capabilities.uac_bypass}
                            onChange={(v) => setConfig({...config, capabilities: {...config.capabilities, uac_bypass: v}})}
                        />
                        <Toggle
                            label="SYSTEM Escalation"
                            checked={config.capabilities.system_escalation}
                            onChange={(v) => setConfig({...config, capabilities: {...config.capabilities, system_escalation: v}})}
                        />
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
                            <div
                                className="bg-ghost-accent h-2.5 rounded-full transition-all duration-500"
                                style={{ width: `${currentProgress}%` }}
                            ></div>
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
