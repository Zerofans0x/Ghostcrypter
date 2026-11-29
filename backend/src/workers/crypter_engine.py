
import os
import sys
import json
import uuid
import hashlib
import importlib.util
from pathlib import Path


class GhostCrypter:
    def __init__(self):
        ext = ".pyd" if sys.platform == "win32" else ".so"
        base_core_dir = Path(__file__).resolve().parent.parent / "core" / "ghost_crypto" / "target" / "release"

        pyd_candidate = base_core_dir / f"ghost_crypto{ext}"
        dll_candidate = base_core_dir / "ghost_crypto.dll"

        if sys.platform == "win32" and not pyd_candidate.exists() and dll_candidate.exists():
            import shutil
            shutil.copy2(dll_candidate, pyd_candidate)

        self.lib_path = pyd_candidate if pyd_candidate.exists() else dll_candidate
        self.lib = None

        try:
            if self.lib_path.exists():
                spec = importlib.util.spec_from_file_location("ghost_crypto", str(self.lib_path))
                if spec and spec.loader:
                    mod = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(mod)
                    self.lib = mod
                    print(f"✅ Rust Core Loaded: {self.lib_path}")
            else:
                print(f"🔶 Rust Core in Mock Mode ({self.lib_path} not found)")
        except Exception as e:
            print(f"⚠️ Could not load Rust core: {e}")

    def build_uuid(self) -> str:
        if self.lib and hasattr(self.lib, "build_uuid"):
            return self.lib.build_uuid()
        return str(uuid.uuid4())

    def generate_key(self) -> str:
        if self.lib and hasattr(self.lib, "generate_key"):
            return self.lib.generate_key()
        return hashlib.sha256(os.urandom(32)).hexdigest()

    def hash_payload(self, data: bytes) -> str:
        if self.lib and hasattr(self.lib, "hash_payload"):
            return self.lib.hash_payload(list(data))
        return hashlib.sha256(data).hexdigest()

    def encrypt(self, data: bytes, key_hex: str) -> bytes:
        if self.lib and hasattr(self.lib, "encrypt_payload"):
            return bytes(self.lib.encrypt_payload(list(data), key_hex))
        return data + b"[ENCRYPTED]"

    def decrypt(self, data: bytes, key_hex: str) -> bytes:
        if self.lib and hasattr(self.lib, "decrypt_payload"):
            return bytes(self.lib.decrypt_payload(list(data), key_hex))
        if data.endswith(b"[ENCRYPTED]"):
            return data[: -len(b"[ENCRYPTED]")]
        return data

    def process(self, payload_data: bytes, config: dict) -> bytes:
        if self.lib and hasattr(self.lib, "run_protector"):
            return bytes(self.lib.run_protector(list(payload_data), json.dumps(config)))
        key = self.generate_key()
        return self.encrypt(payload_data, key)

    def protect(self, payload_data: bytes, config: dict) -> bytes:
        return self.process(payload_data, config)


crypter = GhostCrypter()
engine = crypter

