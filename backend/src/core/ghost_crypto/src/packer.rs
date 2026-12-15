const LOADER_MAGIC: &[u8; 4] = b"GHST"; // Changed to 4 bytes

use rand::Rng;

pub fn pack_exe_loader(template: Vec<u8>, key_hex: &str, encrypted: Vec<u8>) -> PyResult<Vec<u8>> {
    let mut out = template;
    let mut rng = rand::thread_rng();

    // === Randomize DOS Header (Offsets 3-6, 9-10, 15) ===
    // This prevents hash collision & static scanning
    if out.len() > 16 {
        for offset in &[3, 4, 5, 6, 9, 10, 15] {
            if *offset < out.len() {
                out[*offset] = rng.gen();
            }
        }
    }

    // === Dynamic Marker (6 random bytes before payload) ===
    let magic_marker: [u8; 6] = rng.gen();
    out.extend_from_slice(b"GHST!"); // Shortened fixed anchor
    out.extend_from_slice(&magic_marker); // Unique per build
    out.extend_from_slice(key_hex.as_bytes()); // 64 bytes
    out.extend_from_slice(&encrypted);

    println!("🔐 Builder: Payload = {} bytes, Magic = {:02x?}", 
        out.len(), &out[out.len()-64-encrypted.len()..]);

    Ok(out)
}
