import sys
sys.path.insert(0, 'src')

# Load Rust lib manually if needed
# from src.core.ghost_crypto import ghost_crypto

from src.workers.crypter_engine import crypter

if __name__ == "__main__":
    print("Testing GhostCrypter Rust Engine...")
    
    uuid = crypter.build_uuid()
    print(f"✓ Build UUID: {uuid}")
    
    key = crypter.generate_key()
    print(f"✓ AES Key Generated: {key}")
    
    data = b"Hello World from Rust"
    hashed = crypter.hash_payload(data)
    print(f"✓ Hash: {hashed}")
    
    print("All tests passed!")
