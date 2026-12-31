#!/bin/bash
set -euxo pipefail

# Instalar Docker y Git (Amazon Linux 2023)
dnf update -y
dnf install -y docker git
systemctl enable --now docker

# Clonar el repositorio del taller
REPO_URL="https://github.com/jecastros24/coding-cd-act7.git"
APP_DIR="/opt/app"
rm -rf "$APP_DIR"
git clone "$REPO_URL" "$APP_DIR"
cd "$APP_DIR"

# Construir y ejecutar el contenedor
docker build -t stock-market:2.0 .
docker run -d --name stock-market --restart unless-stopped -p 5000:5000 stock-market:2.0
