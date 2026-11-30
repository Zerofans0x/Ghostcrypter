import json

import ghost_crypto as gc


class Engine:
    """Thin wrapper over the Rust core (installed via maturin wheel).

    All byte-typed returns from PyO3 come back as Python lists —
    every method here converts them to bytes before returning.
    """

    def init_build(self) -> tuple:
        """Returns (build_uuid, fresh AES-256 key as hex)."""
        return gc.build_uuid(), gc.generate_key()

    def process(self, payload_data: bytes, config: dict) -> bytes:
        """Runs the full protection core (bypasses + format packing)."""
        return bytes(gc.run_protector(payload_data, json.dumps(config)))

    def encrypt(self, data: bytes, key_hex: str) -> bytes:
        return bytes(gc.encrypt_payload(data, key_hex))

    def decrypt(self, data: bytes, key_hex: str) -> bytes:
        return bytes(gc.decrypt_payload(data, key_hex))

    def hash(self, data: bytes) -> str:
        return gc.hash_payload(data)


engine = Engine()
