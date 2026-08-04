#!/usr/bin/env bash
# One-command downloader — copies EVERY file from the Projectile_Calculations
# GitHub repository into the folder you run it in.
#
# For Linux / macOS / Git Bash on Windows. No git needed — just curl + tar.
#
# Usage:
#     bash download_project.sh
#
# Run it inside the folder where you want the files to appear.

set -euo pipefail

REPO_URL="https://github.com/Mehmood-Gits/Projectile_Calculations/archive/refs/heads/main.tar.gz"

echo "Downloading all files from Mehmood-Gits/Projectile_Calculations ..."
# --strip-components=1 removes the top-level "Projectile_Calculations-main/"
# folder so the files land directly in the current directory.
curl -L "$REPO_URL" | tar -xz --strip-components=1

echo "Done! All repository files have been copied into: $(pwd)"
