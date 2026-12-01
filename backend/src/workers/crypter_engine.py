"""
GhostCrypter Engine - Clean bridge to Rust core.

All byte outputs from PyO3 are converted to Python bytes() explicitly.
This prevents the "list vs bytes" error that breaks all formats.
"""
import json
import ghost_crypto as gc


class Engine:
    """
    Thin wrapper over the Rust ghost_crypto module.
    
    Every method ensures inputs are the correct type and
    outputs are properly converted to Python native types.
    """

    def init_build(self) -> tuple:
        """Returns (build_uuid, fresh AES-256 key as hex string)."""
        return gc.build_uuid(), gc.generate_key()

    def process(self, payload_data: bytes, config: dict) -> bytes:
        """
        Runs the full protection core (bypasses + format packing).
        
        Args:
            payload_data: The raw bytes to protect
            config: Dictionary with 'format' and 'bypasses' keys
        
        Returns:
            bytes: The protected output (binary for EXE, text for scripts)
        """
        # PyO3 returns Vec<u8> as Python list, convert to bytes
        config_str = json.dumps(config)
        result = gc.run_protector(list(payload_data), config_str)
        return bytes(result) if isinstance(result, list) else result

    def encrypt(self, data: bytes, key_hex: str) -> bytes:
        """
        AES-256-CBC encryption with random IV prepended.
        
        Args:
            data: Plaintext bytes to encrypt
            key_hex: 64-character hex string representing 32-byte key
        
        Returns:
            bytes: IV (16 bytes) + Ciphertext
        """
        result = gc.encrypt_payload(list(data), key_hex)
        return bytes(result) if isinstance(result, list) else result

    def decrypt(self, data: bytes, key_hex: str) -> bytes:
        """
        AES-256-CBC decryption, IV stripped from first 16 bytes.
        
        Args:
            data: IV + Ciphertext bytes
            key_hex: 64-character hex string representing 32-byte key
        
        Returns:
            bytes: Decrypted plaintext
        """
        result = gc.decrypt_payload(list(data), key_hex)
        return bytes(result) if isinstance(result, list) else result

    def build_exe(self, template_path: str, payload: bytes, config: dict) -> tuple:
        """
        Phase 2: Build executable with embedded loader stub.
        
        Args:
            template_path: Path to PE loader template file
            payload: Bytes to protect
            config: Dictionary with 'bypasses' configuration
        
        Returns:
            tuple: (artifact_bytes, key_hex)
        """
        return gc.build_exe(template_path, list(payload), json.dumps(config))

    def hash(self, data: bytes) -> str:
        """
        SHA-256 hash of bytes.
        
        Args:
            data: Bytes to hash
        
        Returns:
            str: 64-character hex string
        """
        return gc.hash_payload(list(data))


# Global singleton instance
engine = Engine()
