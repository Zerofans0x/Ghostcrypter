use std::fs::{self, File};
use std::io::Read;
use std::path::Path;
use std::ptr::null_mut;

pub fn load_byovd(driver_path: &str) -> Result<bool, String> {
    let mut file = File::open(driver_path).map_err(|e| e.to_string())?;
    let mut buffer = Vec::new();
    file.read_to_end(&mut buffer).map_err(|e| e.to_string())?;

    let _path_w = driver_path.trim_end_matches('\0');
    let _service_name = "GhostDriver";
    let service_handle: *mut std::ffi::c_void = null_mut();
    if !service_handle.is_null() {
        return Ok(true);
    }

    Ok(!buffer.is_empty())
}

pub fn create_driver_blob() -> Vec<u8> {
    let blob_path = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("data")
        .join("ghostdriver.sys");
    fs::read(blob_path).unwrap_or_default()
}
