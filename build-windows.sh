#!/usr/bin/env bash
set -e
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

python -m PyInstaller --noconfirm --clean NOXIA.spec

echo "Build finished: dist/NOXIA/NOXIA.exe"