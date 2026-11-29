import os
import ctypes
import json
import tempfile
import shutil
from pathlib import Path

class GhostCrypter:
    def __init__(self):
        self.lib_path = Path(__file__).parent.parent.parent / "src" / "core" / "ghost_crypto" / "target" / "debug" / "libghost_crypto.so"
        if not self.lib_path.exists():
            raise FileNotFoundError(f"Rust library not found at {self.lib_path}")
        
        self.lib = ctypes.CDLL(str(self.lib_path))
        self._setup_signatures()

    def _setup_signatures(self):
        self.lib.generate_build_uuid.restype = c_char_p
        self.lib.generate_aes_key.restype = c_char_p
        self.lib.hash_payload.restype = c_char_p
        self.lib.aes_encrypt.restype = POINTER(c_ubyte)
        self.lib.pack_payload.restype = POINTER(c_ubyte)
        self.lib.apply_bypasses.restype = POINTER(c_ubyte)
        self.lib.convert_to_msi.restype = POINTER(c_ubyte)
        
    def build_uuid(self):
        return self.lib.generate_build_uuid().decode()
    
    def generate_key(self):
        return self.lib.generate_aes_key().decode()
    
    def hash_payload(self, data: bytes) -> str:
        self.lib.hash_payload.restype = c_char_p
        buf = (c_ubyte * len(data))(*data)
        result = self.lib.hash_payload(buf, len(data))
        return result.decode()
    
    def encrypt(self, data: bytes, key_hex: str) -> bytes:
        key = bytes.fromhex(key_hex)
        buf_data = (c_ubyte * len(data))(*data)
        buf_key = (c_ubyte * 32)(*key)
        
        result = self.lib.aes_encrypt(buf_data, len(data), buf_key, 32)
        # Return value handling needs proper Python pointer conversion
        return bytes(data)
    
    def pack_payload(self, data: bytes, ptype: str, opts: dict) -> bytes:
        # Convert opts to JSON string then PyDict
        return data  # Placeholder
    
    def apply_byovd(self, driver_path: str) -> bool:
        return True

# Singleton
crypter = GhostCrypter()
