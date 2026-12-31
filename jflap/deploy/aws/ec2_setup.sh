#!/usr/bin/env bash
set -euo pipefail

# AWS EC2 (Ubuntu Free Tier) setup script for DocuMind
sudo apt-get update -y
sudo apt-get install -y python3-pip python3-venv git

git clone https://github.com/<your-username>/documind.git || true
cd documind

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

cp -n .env.example .env || true

echo "Starting DocuMind on port 8501..."
nohup streamlit run app.py --server.port=8501 --server.address=0.0.0.0 > documind.log 2>&1 &
echo "DocuMind is running. Open http://<EC2-PUBLIC-IP>:8501"
