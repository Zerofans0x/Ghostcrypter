// import React, { useEffect } from 'react';
// import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
// import Builder from '../src/store/components/Builder';
// import './index.css';

// function App() {
//   // Effect to poll if needed, usually handled in component
//   const [currentProgress, setCurrentProgress] = React.useState(0);
//   const [logs, setLogs] = React.useState("");

//   useEffect(() => {
//     // Simple polling for demo (In builder this connects to store)
//     const poll = setInterval(() => {
//         if(Math.random() > 0.5) {
//              setCurrentProgress(prev => Math.min(prev + 10, 100));
//              setLogs(prev => "Updating status...");
//         }
//     }, 1000);
//     return () => clearInterval(poll);
//   }, [])

//   return (
//     <Router>
//       <div className="bg-ghost-900 min-h-screen">
//         <nav className="bg-ghost-800 p-4 border-b border-ghost-700">
//           <div className="max-w-4xl mx-auto font-bold text-ghost-accent flex justify-between items-center">
//             <span>GhostCrypter</span>
//             <span className="text-white text-xs">v0.1.0 Alpha</span>
//           </div>
//         </nav>
//         <Routes>
//           <Route path="/" element={<Builder currentProgress={currentProgress} logs={logs} />} />
//         </Routes>
//       </div>
//     </Router>
//   );
// }

// export default App;


import React, { useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Builder from './store/components/Builder';
import { useAppStore } from './store/store';
import './index.css';

function App() {
    const { currentBuildProgress, builds } = useAppStore();
    const [logs, setLogs] = useAppStore(state => [state.logs, state.setLogs]);

    useEffect(() => {
        // Polling for build status
        const poll = setInterval(() => {
            useAppStore.getState().checkBuildProgress();
        }, 2000);
        return () => clearInterval(poll);
    }, []);

    return (
        <Router>
            <div className="bg-ghost-900 min-h-screen">
                <nav className="bg-ghost-800 p-4 border-b border-ghost-700">
                    <div className="max-w-4xl mx-auto font-bold text-ghost-accent flex justify-between items-center">
                        <span>GhostCrypter</span>
                        <span className="text-white text-xs">v0.1.0 Alpha</span>
                    </div>
                </nav>
                <Routes>
                    <Route path="/" element={
                        <Builder currentProgress={currentBuildProgress} logs={logs} />
                    } />
                </Routes>
            </div>
        </Router>
    );
}

export default App;
