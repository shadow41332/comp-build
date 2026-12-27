# Comp Build

## Builds

### CompBuild-Offline.apk (~1.3GB)
- Offline mode with bots (Air's original LAN URLs for fast fail to offline)
- Fat APK with OBB embedded - no separate OBB needed
- OBB verification bypassed
- Package: com.ProjectComp.Build

### CompBuild-Online.apk (~1.3GB)
- Online build pointing to Rigel servers
- Mothership: rigel-ms.wwiggles.org
- Dashboard: rigel.wwiggles.org
- EOS Gateway: rigel-eos.wwiggles.org (via hook)
- Requires backend server running

### OGScraprun-7575.apk (~1.1GB)
- Build 7575 with OG Scraprun
- Original OVR SDK + changed package name (offline fallback)
- Fat APK with OBB embedded
- Package: com.GUT.OGScraprun0

## Install
1. Download APK from releases
2. Uninstall any previous version first
3. Sideload via SideQuest or adb install
4. Launch from Unknown Sources
