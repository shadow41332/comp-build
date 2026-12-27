# Comp Build

Competitive VR build based on Orion Drift.

## Builds

| File | Description |
|------|-------------|
| `CompBuild-Online-v3.apk` | **Latest** - Online build with rigel server connection |
| `CompBuild-Offline-v2.apk` | Offline-only build (no server) |
| `ProjectComp-Build-1.0.42392.apk` | Air's original offline build (reference) |
| `OrionDrift-1.0.42392-base.apk` | Original OD APK (reference) |
| `main.61246682.com.ProjectComp.Build.obb` | **Patched OBB** - Mothership URL set to rigel server |

## Install (Quest)

1. Download `CompBuild-Online-v3.apk` and sideload it
2. Download `main.61246682.com.ProjectComp.Build.obb`
3. Place the OBB at: `/sdcard/Download/CompBuild/main.61246682.com.ProjectComp.Build.obb`
4. Launch the game

## Online v3 Patches

**APK:**
- EOS redirect hook (epicgames.dev -> rigel-eos.wwiggles.org)
- Dashboard URL (-> rigel.wwiggles.org)
- OBB reads from `/sdcard/Download/CompBuild/`

**OBB:**
- Mothership BaseUrl (-> https://rigel-ms.wwiggles.org)
