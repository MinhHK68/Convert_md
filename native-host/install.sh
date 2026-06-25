#!/usr/bin/env bash
# Convert_md Native Host Installer
# Run this script to register the native messaging host with Chrome

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOST_SCRIPT="$SCRIPT_DIR/convert_md-host.py"
MANIFEST="$SCRIPT_DIR/com.convert_md.host.json"

echo "╔══════════════════════════════════════╗"
echo "║   Convert_md Native Host Installer   ║"
echo "╚══════════════════════════════════════╝"
echo ""

# ─── Check Python ────────────────────────────────────────────────────────────
PYTHON=$(command -v python3 || command -v python)
if [ -z "$PYTHON" ]; then
  echo "✗ Python 3 is required but not found."
  exit 1
fi
echo "✓ Python: $PYTHON"

# ─── Install markitdown ───────────────────────────────────────────────────────
echo ""
echo "Installing markitdown (universal document converter)…"
$PYTHON -m pip install markitdown[all] --quiet || echo "  (pip install failed — try: pip install markitdown)"

# ─── Install host script ──────────────────────────────────────────────────────
INSTALL_PATH="/usr/local/bin/convert_md-host"
echo ""
echo "Installing host script to $INSTALL_PATH…"
cp "$HOST_SCRIPT" "$INSTALL_PATH"
chmod +x "$INSTALL_PATH"
# Update shebang to use actual python path
sed -i "1s|.*|#!$PYTHON|" "$INSTALL_PATH" 2>/dev/null || true
echo "✓ Host script installed"

# ─── Get Extension ID ────────────────────────────────────────────────────────
echo ""
read -p "Enter your Chrome extension ID (from chrome://extensions): " EXT_ID
if [ -z "$EXT_ID" ]; then
  echo "✗ Extension ID required."
  exit 1
fi

# ─── Update manifest with extension ID ───────────────────────────────────────
MANIFEST_TMP=$(mktemp)
sed "s/YOUR_EXTENSION_ID_HERE/$EXT_ID/" "$MANIFEST" > "$MANIFEST_TMP"

# ─── Register manifest ────────────────────────────────────────────────────────
OS="$(uname -s)"
case "$OS" in
  Darwin)
    CHROME_DIR="$HOME/Library/Application Support/Google/Chrome/NativeMessagingHosts"
    BRAVE_DIR="$HOME/Library/Application Support/BraveSoftware/Brave-Browser/NativeMessagingHosts"
    EDGE_DIR="$HOME/Library/Application Support/Microsoft Edge/NativeMessagingHosts"
    ;;
  Linux)
    CHROME_DIR="$HOME/.config/google-chrome/NativeMessagingHosts"
    BRAVE_DIR="$HOME/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts"
    EDGE_DIR="$HOME/.config/microsoft-edge/NativeMessagingHosts"
    ;;
  *)
    echo "⚠ Manual install required on Windows."
    echo "  Copy com.convert_md.host.json to:"
    echo "  %LOCALAPPDATA%\\Google\\Chrome\\User Data\\NativeMessagingHosts\\"
    cat "$MANIFEST_TMP"
    exit 0
    ;;
esac

echo ""
echo "Registering native messaging manifest…"
for DIR in "$CHROME_DIR" "$BRAVE_DIR" "$EDGE_DIR"; do
  mkdir -p "$DIR"
  cp "$MANIFEST_TMP" "$DIR/com.convert_md.host.json"
  echo "✓ Registered in: $DIR"
done

rm -f "$MANIFEST_TMP"

echo ""
echo "╔══════════════════════════════════════╗"
echo "║   Installation complete!             ║"
echo "║                                      ║"
echo "║   Reload the extension in Chrome,    ║"
echo "║   then test via Settings → Local.    ║"
echo "╚══════════════════════════════════════╝"
