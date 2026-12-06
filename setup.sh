#!/usr/bin/env bash
# Instala lo necesario para generar los reels (voz offline, render y fuentes ya incluidas).
set -e
cd "$(dirname "$0")"
python3 -m pip install --break-system-packages -q kokoro-onnx soundfile numpy edge-tts pillow 2>/dev/null || python3 -m pip install -q kokoro-onnx soundfile numpy edge-tts pillow
python3 -c "import playwright" 2>/dev/null || python3 -m pip install --break-system-packages -q playwright
# En la nube (proxy con certificado propio) edge-tts falla con ClientConnectorCertificateError: suma el certificado del proxy a certifi.
if [ -f /root/.ccr/ca-bundle.crt ]; then C=$(python3 -c "import certifi;print(certifi.where())" 2>/dev/null) && [ -n "$C" ] && ! grep -q "ccr-proxy-added" "$C" && { echo "# ccr-proxy-added" >> "$C"; cat /root/.ccr/ca-bundle.crt >> "$C"; } || true; fi
command -v ffmpeg >/dev/null || { echo "Falta ffmpeg"; exit 1; }
python3 - <<'EOF'
import sys; sys.path.insert(0, "engine")
from build import ensure_model
ensure_model()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    p.chromium.launch().close()
print("[setup] listo: voz, navegador y ffmpeg disponibles")
EOF
