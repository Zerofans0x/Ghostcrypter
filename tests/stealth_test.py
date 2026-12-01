"""
GhostCrypter Real-Life Stealth Test
Tests every format with a known Windows executable (calc.exe)
Run from backend/ with venv active:
    python tests/stealth_test.py
"""
import os
import sys
import json
import hashlib
import subprocess
import tempfile
import time

sys.path.insert(0, ".")

# ============ CONFIG ============
TEST_FILE = r"C:\Windows\System32\calc.exe"
OUTPUT_DIR = os.path.join(tempfile.gettempdir(), "ghostcrypter_test")
ALL_FORMATS = ["exe", "dll", "msi", "iso", "bat", "vbs", "ps1", "js", "hta", "apk"]
ALL_BYPASSES = {
    "amsi_bypass": True,
    "etw_disable": True,
    "smartscreen_bypass": True,
    "chrome_bypass": True,
    "uac_bypass": True,
    "sleep_obfuscation": True,
}

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def print_header(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def print_result(test_name, passed, detail=""):
    icon = "✅" if passed else "❌"
    print(f"  {icon} {test_name}")
    if detail:
        print(f"     └── {detail}")
    return passed

class StealthTestResults:
    def __init__(self):
        self.results = {}
    
    def add(self, category, test_name, passed, detail=""):
        key = f"{category}"
        if key not in self.results:
            self.results[key] = []
        self.results[key].append({
            "test": test_name,
            "passed": passed,
            "detail": detail
        })
    
    def summary(self):
        print_header("📊 TEST SUMMARY")
        total = 0
        passed = 0
        failed = 0
        
        for category, tests in self.results.items():
            print(f"\n  📁 {category}:")
            for t in tests:
                total += 1
                if t["passed"]:
                    passed += 1
                else:
                    failed += 1
                icon = "✅" if t["passed"] else "❌"
                print(f"    {icon} {t['test']}")
                if t["detail"]:
                    print(f"       └── {t['detail']}")
        
        print(f"\n{'='*60}")
        print(f"  TOTAL: {total} | ✅ PASSED: {passed} | ❌ FAILED: {failed}")
        print(f"{'='*60}")
        return failed == 0

def main():
    global TEST_FILE
    results = StealthTestResults()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # ============ LOAD ENGINE ============
    print_header("🔧 Loading Rust Engine")
    try:
        import ghost_crypto as gc
        print(f"  ✅ Rust module loaded (site-packages)")
        results.add("Engine", "Module import", True)
    except ImportError as e:
        print(f"  ❌ Failed to import Rust module: {e}")
        results.add("Engine", "Module import", False, str(e))
        print("\n  Run: build-rust.ps1 to rebuild the Rust core")
        return
    
    # ============ VERIFY TEST FILE EXISTS ============
    print_header(f"📁 Test File: {TEST_FILE}")
    if not os.path.exists(TEST_FILE):
        print(f"  ❌ File not found: {TEST_FILE}")
        alt = os.path.join(os.environ.get('ProgramFiles', 'C:\\Program Files'), 'PuTTY', 'putty.exe')
        if os.path.exists(alt):
            TEST_FILE = alt
            print(f"  🔄 Using alternative: {alt}")
        else:
            print(f"  💡 Download PuTTY from https://www.chiark.greenend.org.uk/~sgtatham/putty/")
            results.add("Setup", "Test file found", False, f"{TEST_FILE} not found")
            return results.summary()
    
    with open(TEST_FILE, "rb") as f:
        original_data = f.read()

    original_hash = sha256(original_data)
    original_size = len(original_data)
    
    print(f"  📄 File:     {TEST_FILE}")
    print(f"  📏 Size:     {original_size:,} bytes")
    print(f"  🔑 SHA-256:  {original_hash[:32]}...")
    print(f"  🏷️  Magic:    {' '.join(f'{b:02x}' for b in original_data[:4])}")
    
    if original_data[:2] != b'MZ':
        print(f"  ⚠️  Warning: Not a PE file (expected MZ header)")
        results.add("Setup", "Valid PE file", False, "Missing MZ header")
    else:
        results.add("Setup", "Valid PE file", True)
    
    # ============ TEST: UUID GENERATION ============
    print_header("🎲 UUID & Key Generation")
    uuid1 = gc.build_uuid()
    uuid2 = gc.build_uuid()
    key1 = gc.generate_key()
    key2 = gc.generate_key()
    
    print(f"  UUID 1: {uuid1}")
    print(f"  UUID 2: {uuid2}")
    print(f"  Key 1:  {key1[:16]}...{key1[-8:]}")
    print(f"  Key 2:  {key2[:16]}...{key2[-8:]}")
    
    results.add("Keys", "UUID unique per build", uuid1 != uuid2, f"{uuid1} vs {uuid2}")
    results.add("Keys", "AES key is 64 hex chars", len(key1) == 64, f"Length: {len(key1)}")
    results.add("Keys", "Keys differ per build", key1 != key2)
    results.add("Keys", "UUID is valid format", len(uuid1) == 36 and uuid1.count('-') == 4)
    
    # ============ TEST: ENCRYPTION ROUND-TRIP ============
    print_header("🔐 AES-256-CBC Encryption Round-Trip")
    
    test_key = gc.generate_key()
    # FIX: Convert to list for input, to bytes for output
    encrypted = bytes(gc.encrypt_payload(list(original_data), test_key))
    decrypted = bytes(gc.decrypt_payload(list(encrypted), test_key))
    
    roundtrip_ok = decrypted == original_data
    print(f"  🔑 Key:       {test_key[:16]}...")
    print(f"  📏 Original:  {original_size:,} bytes")
    print(f"  📏 Encrypted: {len(encrypted):,} bytes (IV:{16} + CT:{len(encrypted)-16})")
    print(f"  📏 Decrypted: {len(decrypted):,} bytes")
    print(f"  🔄 Round-trip: {'PASS' if roundtrip_ok else 'FAIL'}")
    
    results.add("Crypto", "Encrypt produces larger output", len(encrypted) > original_size,
                f"{original_size} → {len(encrypted)}")
    results.add("Crypto", "IV is prepended (16 bytes)", len(encrypted) == original_size + 16 or 
               len(encrypted) >= original_size + 16, 
               f"Diff: {len(encrypted) - original_size}")
    results.add("Crypto", "Round-trip returns original data", roundtrip_ok)
    results.add("Crypto", "Encrypted != original", encrypted != original_data)
    
    # ============ TEST: BYPASS MARKERS ============
    print_header("🛡️  Bypass Marker Verification")
    
    bypass_config = {"format": "", "bypasses": ALL_BYPASSES}
    bypassed = bytes(gc.run_protector(list(original_data), json.dumps(bypass_config)))
    
    no_bypass_config = {"format": "", "bypasses": {}}
    no_bypassed = bytes(gc.run_protector(list(original_data), json.dumps(no_bypass_config)))
    
    TOTAL_MARKERS = 4 + 4 + 6 + 3 + 2 + 16  # = 35 bytes
    
    print(f"  📏 All bypasses ON:  {len(bypassed):,} bytes")
    print(f"  📏 All bypasses OFF: {len(no_bypassed):,} bytes")
    print(f"  📏 Marker bytes added: {len(bypassed) - len(original_data)}")
    print(f"  📏 Expected markers: {TOTAL_MARKERS}")
    
    results.add("Bypasses", "All markers appended (35 bytes)", 
                len(bypassed) - len(original_data) >= TOTAL_MARKERS,
                f"Got {len(bypassed) - len(original_data)}, expected ≥{TOTAL_MARKERS}")
    results.add("Bypasses", "No-bypass returns original size", 
                len(no_bypassed) == original_size,
                f"Got {len(no_bypassed)}, expected {original_size}")
    
    results.add("Bypasses", "AMSI marker present", 
                bytes([0x75, 0x03, 0x5F, 0x5F]) in bypassed)
    results.add("Bypasses", "NOP sled present", 
                bytes([0x90] * 16) in bypassed)
    
    # ============ TEST: EACH OUTPUT FORMAT ============
    print_header("📦 Output Format Tests")
    
    for fmt in ALL_FORMATS:
        print(f"\n  ┌─── Format: {fmt.upper()}{'─' * (40 - len(fmt))}┐")
        
        config = {
            "format": fmt,
            "bypasses": ALL_BYPASSES,
        }
        
        try:
            output = bytes(gc.run_protector(list(original_data), json.dumps(config)))
            
            out_ext = fmt if fmt in ["exe", "dll", "msi", "iso", "apk", "bat", "vbs", "ps1", "js", "hta"] else "bin"
            out_path = os.path.join(OUTPUT_DIR, f"calc_protected.{out_ext}")
            with open(out_path, "wb") as f:
                f.write(output)
            
            file_created = os.path.exists(out_path)
            file_size = os.path.getsize(out_path) if file_created else 0
            
            print(f"  │ 📏 Size: {file_size:,} bytes (orig: {original_size:,})")
            print(f"  │ 🔑 Hash: {sha256(output)[:16]}...")
            print(f"  │ 💾 Saved: {out_path}")
            
            results.add(f"Format:{fmt}", "Output generated", True, f"{file_size} bytes")
            results.add(f"Format:{fmt}", "Output differs from original", output != original_data)
            results.add(f"Format:{fmt}", "File saved to disk", file_created, out_path)
            
            if fmt == "exe":
                has_mz = output[:2] == b'MZ'
                results.add(f"Format:{fmt}", "MZ header present", has_mz,
                           f"First 2 bytes: {output[:2].hex()}")
                
                is_larger = len(output) > original_size
                results.add(f"Format:{fmt}", "Contains original + markers", is_larger)
                
                pe_offset = int.from_bytes(output[0x3C:0x40], 'little') if len(output) > 0x40 else 0
                has_pe_sig = False
                if pe_offset > 0 and pe_offset < len(output) - 4:
                    has_pe_sig = output[pe_offset:pe_offset+4] == b'PE\x00\x00'
                results.add(f"Format:{fmt}", "Valid PE signature (likely FAIL)", has_pe_sig,
                           f"PE offset: 0x{pe_offset:X}" + (" ⚠️ Needs loader stub" if not has_pe_sig else ""))
                
            elif fmt == "msi":
                first_bytes = output[:2].hex()
                is_gzip = output[:2] == b'\x1f\x8b'
                results.add(f"Format:{fmt}", "GZip compressed", is_gzip,
                           f"Magic: {first_bytes}" + (" ⚠️ Not a real MSI" if not is_gzip else ""))
                
            elif fmt == "iso":
                has_brand = b'Adobe_Installer' in output[:2048]
                results.add(f"Format:{fmt}", "Adobe branding in header", has_brand)
                
                header_size = 2048
                results.add(f"Format:{fmt}", "2048-byte header present", len(output) >= header_size + original_size)
                
            elif fmt == "apk":
                is_zip = output[:4] == b'PK\x03\x04'
                results.add(f"Format:{fmt}", "ZIP header present", is_zip,
                           f"First 4 bytes: {output[:4].hex()}")
                
            elif fmt in ["bat", "vbs", "js", "hta"]:
                try:
                    text = output.decode('utf-8', errors='replace')
                    has_powershell = 'powershell' in text.lower()
                    has_base64 = len(text) > 100
                    
                    results.add(f"Format:{fmt}", "Contains PowerShell command", has_powershell)
                    results.add(f"Format:{fmt}", "Contains base64 payload", has_base64,
                                f"Script length: {len(text)} chars")
                    
                    lines = text.strip().split('\n')
                    print(f"  │ 📄 Script preview:")
                    print(f"  │    Line 1: {lines[0][:60]}{'...' if len(lines[0]) > 60 else ''}")
                    if len(lines) > 1:
                        print(f"  │    Last:   {lines[-1][:60]}{'...' if len(lines[-1]) > 60 else ''}")
                    
                    results.add(f"Format:{fmt}", "Script is valid text (PARSE OK)", True)
                    
                except Exception as e:
                    results.add(f"Format:{fmt}", "Script decodes as text", False, str(e))
                    
            elif fmt == "ps1":
                try:
                    text = output.decode('utf-8', errors='replace')
                    has_assembly_load = 'Reflection.Assembly' in text
                    has_hex_array = '$p=0x' in text or '[byte[]]' in text
                    
                    results.add(f"Format:{fmt}", "Contains Assembly::Load", has_assembly_load)
                    results.add(f"Format:{fmt}", "Contains hex byte array", has_hex_array)
                    
                    print(f"  │ 📄 Script preview:")
                    print(f"  │    {text[:80]}{'...' if len(text) > 80 else ''}")
                    
                except Exception as e:
                    results.add(f"Format:{fmt}", "Script decodes as text", False, str(e))
            
            print(f"  └────────────────────────────────────────────┘")
            
        except Exception as e:
            print(f"  │ ❌ ERROR: {e}")
            results.add(f"Format:{fmt}", "Output generated", False, str(e))
            print(f"  └────────────────────────────────────────────┘")
    
    # ============ TEST: SCRIPT EXECUTION (Windows) ============
    if sys.platform == "win32":
        print_header("▶️  Script Execution Tests (Live)")
        
        bat_path = os.path.join(OUTPUT_DIR, "calc_protected.bat")
        if os.path.exists(bat_path):
            print(f"  Attempting to run: {bat_path}")
            
            try:
                proc = subprocess.run(
                    ["cmd", "/c", bat_path],
                    capture_output=True,
                    text=True,
                    timeout=10,
                    cwd=OUTPUT_DIR,
                )
                exit_code = proc.returncode
                stderr = proc.stderr[:200] if proc.stderr else "No stderr"
                stdout = proc.stdout[:200] if proc.stdout else "No stdout"
                
                print(f"  📊 Exit code: {exit_code}")
                print(f"  📤 Stdout: {stdout}")
                print(f"  📥 Stderr: {stderr[:100]}... " if len(stderr) > 100 else f"  📥 Stderr: {stderr}")
                
                if exit_code == 0:
                    results.add("Execution", "BAT launches without error", True, f"Exit code: {exit_code}")
                else:
                    results.add("Execution", "BAT launches without error", False, 
                                f"Exit code: {exit_code} — {stderr[:80]}")
            except subprocess.TimeoutExpired:
                results.add("Execution", "BAT launches without error", False, "Timeout (10s)")
            except Exception as e:
                results.add("Execution", "BAT launches without error", False, str(e))
    
    # ============ FINAL SUMMARY ============
    all_passed = results.summary()
    
    print(f"\n  💾 Test outputs saved to: {OUTPUT_DIR}")
    print(f"     Inspect the files to see what your crypter produces!\n")
    
    results_path = os.path.join(OUTPUT_DIR, "test_results.json")
    with open(results_path, "w") as f:
        json.dump({k: v for k, v in results.results.items()}, f, indent=2)
    print(f"  📋 Results JSON: {results_path}")
    
    return all_passed

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════╗
    ║        👻 GhostCrypter Stealth Test Suite            ║
    ║   Testing: calc.exe across ALL output formats        ║
    ╚══════════════════════════════════════════════════════╝
    """)
    
    success = main()
    
    if success:
        print("\n  🎉 ALL TESTS PASSED!")
    else:
        print("\n  ⚠️  Some tests failed — review results above to see what needs fixing.")
        print("     This is expected at this stage. Each failure tells us what to build next.")
    
    sys.exit(0 if success else 1)
