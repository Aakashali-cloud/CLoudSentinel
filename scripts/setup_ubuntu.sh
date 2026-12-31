#!/usr/bin/env bash
# CloudSentinel free Ubuntu setup: Git, Python, Node.js 20, Docker + Compose.
# Everything installed here is free/open-source. Run: bash scripts/setup_ubuntu.sh
set -euo pipefail

echo "==> Updating package lists..."
sudo apt-get update

echo "==> Installing base tools (git, python, curl, unzip)..."
sudo apt-get install -y git python3 python3-venv python3-pip curl unzip ca-certificates gnupg

echo "==> Installing Docker (official Docker apt repository)..."
sudo install -m 0755 -d /etc/apt/keyrings
if [ ! -f /etc/apt/keyrings/docker.asc ]; then
  sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
  sudo chmod a+r /etc/apt/keyrings/docker.asc
fi
. /etc/os-release
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu ${VERSION_CODENAME} stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker || true
sudo usermod -aG docker "$USER"

echo "==> Installing Node.js 20 (NodeSource apt repository)..."
if [ ! -f /etc/apt/keyrings/nodesource.gpg ]; then
  curl -fsSL https://deb.nodesource.com/gpgkey/nodesource-repo.gpg.key \
    | sudo gpg --dearmor -o /etc/apt/keyrings/nodesource.gpg
fi
echo "deb [signed-by=/etc/apt/keyrings/nodesource.gpg] https://deb.nodesource.com/node_20.x nodistro main" \
  | sudo tee /etc/apt/sources.list.d/nodesource.list > /dev/null
sudo apt-get update
sudo apt-get install -y nodejs

echo ""
echo "==> Versions installed:"
git --version
python3 --version
node --version
npm --version
docker --version
docker compose version || true
echo ""
echo "IMPORTANT: log out and log back in (or restart) so Docker works"
echo "without sudo, then test with:  docker run hello-world"
