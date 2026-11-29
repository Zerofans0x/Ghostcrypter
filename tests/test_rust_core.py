import sys
sys.path.insert(0, 'backend/src')

def test_ghost_crypto():
    print("🧪 Testing Rust Core Integration...")
    print("=" * 40)
    
    try:
        from workers.crypter_engine import crypter
        
        # 1. Test UUID
        uuid = crypter.build_uuid()
        print(f"✅ UUID Generate: {uuid}")
        
        # 2. Test Key Gen
        key = crypter.generate_key()
        print(f"✅ AES Key: {key[:16]}... (32 bytes)")
        
        # 3. Test Hash
        test_data = b"GhostCrypter Test Payload"
        hash_result = crypter.hash_payload(test_data)
        print(f"✅ SHA256 Hash: {hash_result[:16]}...")
        
        # 4. Test Encrypt/Decrypt
        encrypted = crypter.encrypt(test_data, key)
        decrypted = crypter.decrypt(encrypted, key)
        assert decrypted == test_data, "Decryption failed!"
        print(f"✅ Encrypt/Decrypt: MATCH")
        
        # 5. Test Protect
        config = {
            "bypasses": {"amsi": True, "etw": True},
            "format": "exe"
        }
        protected = crypter.protect(test_data, config)
        print(f"✅ Protect Payload: {len(protected)} bytes")
        
        print("=" * 40)
        print("🎉 ALL TESTS PASSED!")
        return True
        
    except FileNotFoundError as e:
        print(f"❌ Library Not Found: {e}")
        print("👉 Make sure libghost_crypto.dll is in backend/src/")
        return False
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_ghost_crypto()
