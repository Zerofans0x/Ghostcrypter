use pyo3::prelude::*;
use std::io::Write;
use flate2::write::GzEncoder;
use flate2::Compression;

pub fn pack_exe(data: Vec<u8>) -> Result<Vec<u8>, PyErr> {
    let mut pe = vec![0x4D, 0x5A]; // MZ Header
    pe.extend_from_slice(&data);
    Ok(pe)
}

pub fn pack_dll(data: Vec<u8>) -> Result<Vec<u8>, PyErr> {
    Ok(data)
}

pub fn pack_msi(data: Vec<u8>) -> Result<Vec<u8>, PyErr> {
    let mut encoder = GzEncoder::new(Vec::new(), Compression::default());
    encoder.write_all(&data).unwrap();
    Ok(encoder.finish().unwrap())
}

pub fn pack_iso(data: Vec<u8>) -> Result<Vec<u8>, PyErr> {
    let header = vec![0x00; 2048];
    let mut iso = header;
    iso.extend_from_slice(&data);
    Ok(iso)
}
