"""
Phase 2 test: Build a REAL executable with the x64 loader.
Verifies: gc.build_exe(template, payload, config) -> artifact, key
"""
import os
import sys
import ghost_crypto as gc

TEMPLATE = r"C:\development\startups\Ghostcrypter\backend\src\core\ghost_loader\target\release\ghost_loader.exe"

if not os.path.exists(TEMPLATE):
    print(f"❌ ghost_loader.exe not found at: {TEMPLATE}")
    print("   Run: cd backend\\src\\core\\ghost_loader && cargo build --release")
    sys.exit(1)

print(f"✅ Loader template found ({os.path.getsize(TEMPLATE):,} bytes)")

with open(r"C:\Windows\System32\calc.exe", "rb") as f:
    payload = f.read()
print(f"📄 Payload (calc.exe): {len(payload):,} bytes")

config = '{"format":"exe","bypasses":{"amsi_bypass":true}}'

try:
    result = gc.build_exe(TEMPLATE, list(payload), config)
except Exception as e:
    print(f"❌ build_exe failed: {e}")
    sys.exit(1)

print(f"📦 Raw return type: {type(result)}")

artifact, key = result
if isinstance(artifact, list):
    artifact = bytes(artifact)

OUT_DIR = r"C:\Users\xpert\AppData\Local\Temp\ghostcrypter_test"
os.makedirs(OUT_DIR, exist_ok=True)
OUT = os.path.join(OUT_DIR, "calc_real.exe")

with open(OUT, "wb") as f:
    f.write(artifact)

print(f"✅ Built artifact: {len(artifact):,} bytes")
print(f"🔑 AES key: {key[:16]}...")
print(f"💾 Saved: {OUT}")
print()
print(">>> NOW RUN THIS:")
print(f">>>   cd {OUT_DIR}")
print(">>>   .\\calc_real.exe")
