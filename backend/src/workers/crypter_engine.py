import os
import sys
from pathlib import Path
import uuid
import hashlib
import ctypes

class GhostCrypter:
    def __init__(self):
        if sys.platform == 'win32':
            ext = '.dll'
        else:
            ext = '.so'
            
        self.lib_path = Path(__file__).parent.parent.parent.parent / "src" / "core" / "ghost_crypto" / "target" / "release" / f"ghost_crypto{ext}"
        
        self.lib = None
        
        try:
            if self.lib_path.exists():
                self.lib = ctypes.CDLL(str(self.lib_path))
                print(f"✅ Rust Core Loaded: {self.lib_path}")
            else:
                print(f"🔶 Rust Core in Mock Mode ({self.lib_path} not found)")
        except Exception as e:
            print(f"⚠️ Could not load Rust core: {e}")

    def build_uuid(self):
        if self.lib:
            try:
                return self.lib.generate_build_uuid().decode()
            except:
                pass
        return str(uuid.uuid4())

    def generate_key(self):
        if self.lib:
            try:
                return self.lib.generate_aes_key().decode()
            except:
                pass
        return hashlib.sha256(os.urandom(32)).hexdigest()

    def hash_payload(self, data: bytes) -> str:
        return hashlib.sha256(data).hexdigest()

    def encrypt(self, data: bytes, key_hex: str) -> bytes:
        return data + b"[ENCRYPTED]"

    def process(self, payload_data: bytes, config: dict) -> bytes:
        return self.encrypt(payload_data, self.generate_key())

# Singleton
engine = GhostCrypter()
