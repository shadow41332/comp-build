#!/usr/bin/env python3
"""
GUT OD URL Patcher - patches the mothership server URL in the APK.
Works on Android (Termux), Linux, Mac, Windows.

Usage: python3 patch_url.py GUT-OD-online.apk http://YOUR-IP:90
       python3 patch_url.py GUT-OD-online.apk https://your.domain.com

The URL must be 26 characters or less (including http:// or https://).
"""
import sys, zipfile, os, shutil, subprocess

if len(sys.argv) < 3:
    print("Usage: python3 patch_url.py <apk_file> <new_url>")
    print("  URL must be <= 26 chars (including protocol)")
    print("  Example: python3 patch_url.py GUT-OD-online.apk http://1.2.3.4:90")
    sys.exit(1)

apk = sys.argv[1]
new_url = sys.argv[2].encode()

if len(new_url) > 26:
    print(f"ERROR: URL is {len(new_url)} chars, max is 26")
    print(f"  Your URL: {new_url.decode()}")
    print(f"  Try shorter: use IP instead of domain, or shorter domain")
    sys.exit(1)

ORIG = b'https://rigel.wwiggles.org'
pad = new_url + b'\x00' * (26 - len(new_url))

src = zipfile.ZipFile(apk, 'r')
out = apk.replace('.apk', '-patched.apk')

with zipfile.ZipFile(out, 'w') as dst:
    for item in src.infolist():
        data = src.read(item.filename)
        if item.filename == 'lib/arm64-v8a/libUnreal.so':
            data = bytearray(data)
            idx = data.find(ORIG)
            if idx < 0:
                print("ERROR: Could not find URL in libUnreal.so")
                print("  This APK may already be patched or is the wrong version")
                sys.exit(1)
            for i in range(26):
                data[idx + i] = pad[i]
            data = bytes(data)
            dst.writestr(item, data, compress_type=zipfile.ZIP_DEFLATED)
            print(f"Patched URL: {ORIG.decode()} -> {new_url.decode()}")
        else:
            dst.writestr(item, data, compress_type=item.compress_type)
src.close()

print(f"Output: {out}")
print(f"NOTE: You need to re-sign this APK before installing!")
print(f"  zipalign -f 4 {out} aligned.apk")
print(f"  apksigner sign --ks gut-key.jks --ks-key-alias gutkey \\")
print(f"    --ks-pass pass:gutpass123 --key-pass pass:gutpass123 \\")
print(f"    --v1-signing-enabled true --v2-signing-enabled true \\")
print(f"    --v3-signing-enabled false aligned.apk")
