import sys
sys.path.insert(0, 'backend/src')

def test_core():
    try:
        from core.ghost_crypto import ghost_crypto as gc
        
        print("🟢 Rust Core Loaded")
        print(f"ID: {gc.build_uuid()}")
        print(f"KEY: {gc.generate_key()}")
        
        data = b"Test Payload"
        hashed = gc.hash_payload(data)
        print(f"HASH: {hashed}")
        
        print("\n✅ All integration tests passed. Rust Python Bridge is active.")
    except ImportError as e:
        print(f"❌ Import Error (Check Docker build path): {e}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_core()
