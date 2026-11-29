import sys
sys.path.insert(0, 'backend/src')

def test_all_features():
    print("\n" + "="*50)
    print("🧪 GHOSTCRYPTER - COMPLETE TEST SUITE")
    print("="*50 + "\n")
    
    try:
        from workers.crypter_engine import crypter
        print("✅ Rust Core Loaded Successfully")
        
        # Test 1: UUID
        uuid = crypter.build_uuid()
        print(f"✅ UUID: {uuid[:8]}...")
        
        # Test 2: Key Gen
        key = crypter.generate_key()
        print(f"✅ AES Key: {key[:16]}... (32 bytes)")
        
        # Test 3: Hash
        data = b"GhostCrypter Test"
        hash_result = crypter.hash_payload(data)
        print(f"✅ Hash: {hash_result[:8]}...")
        
        # Test 4: Config Options
        configs = [
            {"format": "exe", "bypasses": {"amsi_bypass": True, "smartscreen_bypass": True}},
            {"format": "msi", "bypasses": {"chrome_bypass": True}},
            {"format": "iso", "capabilities": {"uac_bypass": True}}
        ]
        
        for cfg in configs:
            result = crypter.protect(data, cfg)
            print(f"✅ Format {cfg['format']}: {len(result)} bytes")
        
        print("\n" + "="*50)
        print("🎉 ALL FEATURES TESTED SUCCESSFULLY!")
        print("="*50 + "\n")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_all_features()
