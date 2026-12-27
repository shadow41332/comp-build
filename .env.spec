# GUT Spec Build - Rigel Server Configuration
# Copy this to rigel-server/.env and edit PUBLIC_HOST

# YOUR server's public IP (find with: curl -4 ifconfig.me)
PUBLIC_HOST=YOUR-VPS-IP

# Domain (optional, leave blank for raw IP)
DOMAIN=

# Cloudflare tunnel (optional)
CLOUDFLARED_TUNNEL=
CLOUDFLARED_CREDENTIALS=

# Shared secrets
SERVER_API_KEY=7b93a32d659d7bb73eb74c6f3f46a6a1934d47b383295a878f91ea2852d917d2
DASHBOARD_API_KEY=halcyon-server-key

# Meta app credentials - set to match your App Lab app
META_APP_ID=1358918123966018
META_APP_SECRET=CHANGE_ME

# GUT APK package and signing cert
QUEST_EXPECTED_PACKAGE=com.AnotherAxiom.A2
QUEST_EXPECTED_CERT_SHA=d6e7e8457218cf33a6c640ebb54c8c9780f5086c100a26b60a2a59373aac0566

# MUST match the APK build version
BUILD_VERSION=42392

# Ports
PORT_MOTHERSHIP=90
PORT_STATIONDB=78
PORT_EOS=50
PORT_EOS_WS=80
PORT_DASHBOARD=8080
PORT_DASHBOARD_UI=3000
PORT_ORCH_CTL=9095
PORT_ORCH_AGENT=9100
GAME_UDP_FIRST=7777
GAME_UDP_LAST=7787
INSTALL_DASHBOARD_UI=0

# Security
MANAGE_FIREWALL=1
# Set to 1 for sideloaded client support (REQUIRED for GUT builds)
MOTHERSHIP_INSECURE=0
MOTHERSHIP_ALLOW_NONSTORE=1

# Runtime
INSTALL_DIR=/opt/rigel
SERVICE_USER=rigel
