#!/usr/bin/env python3
"""
Convert_md Native Messaging Host
Converts documents to Markdown locally using pandoc / markitdown / custom parsers.
Also supports saving/deleting temp files and automating file picker dialogs.

Install:
  1. pip install markitdown[all]  (or: pip install pypandoc)
  2. pip install pyautogui pyperclip  (for automated file upload on Claude/Gemini)
  3. Copy this file to /usr/local/bin/convert_md-host
  4. chmod +x /usr/local/bin/convert_md-host
  5. Register the manifest: copy com.convert_md.host.json to:
     macOS: ~/Library/Application Support/Google/Chrome/NativeMessagingHosts/
     Linux: ~/.config/google-chrome/NativeMessagingHosts/
     Windows: Registry + path
"""

import sys
import json
import struct
import os
import tempfile
import traceback
import time

VERSION = "1.1.0"


# ─── Chrome Native Messaging Protocol ────────────────────────────────────────

def read_message():
    raw_length = sys.stdin.buffer.read(4)
    if not raw_length:
        return None
    length = struct.unpack('@I', raw_length)[0]
    raw_message = sys.stdin.buffer.read(length)
    return json.loads(raw_message.decode('utf-8'))


def send_message(data):
    encoded = json.dumps(data).encode('utf-8')
    sys.stdout.buffer.write(struct.pack('@I', len(encoded)))
    sys.stdout.buffer.write(encoded)
    sys.stdout.buffer.flush()


# ─── Converters ───────────────────────────────────────────────────────────────

def convert_file(filename: str, data: bytes) -> str:
    ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''

    # Try markitdown first (Microsoft's universal converter)
    try:
        from markitdown import MarkItDown
        md = MarkItDown()
        with tempfile.NamedTemporaryFile(suffix='.' + ext, delete=False) as f:
            f.write(data)
            tmp_path = f.name
        try:
            result = md.convert(tmp_path)
            return result.text_content
        finally:
            os.unlink(tmp_path)
    except ImportError:
        pass

    # Try pypandoc
    try:
        import pypandoc
        fmt_map = {
            'docx': 'docx', 'doc': 'doc', 'odt': 'odt',
            'pptx': 'pptx', 'xlsx': 'xlsx',
            'html': 'html', 'htm': 'html',
            'rtf': 'rtf', 'rst': 'rst', 'tex': 'latex',
            'txt': 'plain', 'md': 'markdown'
        }
        if ext in fmt_map:
            with tempfile.NamedTemporaryFile(suffix='.' + ext, delete=False) as f:
                f.write(data)
                tmp_path = f.name
            try:
                result = pypandoc.convert_file(tmp_path, 'markdown', format=fmt_map[ext])
                return result
            finally:
                os.unlink(tmp_path)
    except ImportError:
        pass

    # Built-in plain text / markdown passthrough
    if ext in ('txt', 'md', 'markdown', 'csv'):
        return data.decode('utf-8', errors='replace')

    raise RuntimeError(
        f"No converter available for .{ext}. "
        "Install markitdown: pip install markitdown[all]"
    )


# ─── Temp File Management ─────────────────────────────────────────────────────

def save_temp_file(filename: str, content: str) -> str:
    """Save markdown content to a temp file and return its absolute path."""
    # Use system temp dir, preserve original filename stem
    stem = filename.rsplit('.', 1)[0] if '.' in filename else filename
    # Clean filename for filesystem safety
    safe_stem = ''.join(c for c in stem if c.isalnum() or c in '-_ ')[:50]
    if not safe_stem:
        safe_stem = 'convert_md_temp'

    tmp_dir = tempfile.gettempdir()
    # Add a short unique suffix to avoid collisions
    import time as _time
    suffix = str(int(_time.time() * 1000))[-6:]
    tmp_path = os.path.join(tmp_dir, f'{safe_stem}_{suffix}.md')

    with open(tmp_path, 'w', encoding='utf-8') as f:
        f.write(content)

    return tmp_path


def delete_temp_file(path: str) -> bool:
    """Delete a temp file from disk."""
    try:
        if os.path.exists(path):
            os.unlink(path)
        return True
    except Exception:
        return False


# ─── Automated File Upload (pyautogui) ────────────────────────────────────────

def upload_file_via_dialog(file_path: str, delay_ms: int = 800) -> dict:
    """
    After the browser has opened a file picker dialog (via content script clicking
    the attach button), use pyautogui to copy the file path to clipboard and paste it,
    then press Enter. Falls back to typing if pyperclip is not available.

    Returns: { 'ok': True } or { 'ok': False, 'error': '...' }
    """
    try:
        import pyautogui
        import platform

        try:
            import pyperclip
            has_pyperclip = True
        except ImportError:
            has_pyperclip = False

        # Wait for the file picker dialog to fully open
        time.sleep(delay_ms / 1000.0)

        system = platform.system()

        if system == 'Windows':
            # Windows file picker: Alt+N focuses the "File name" field reliably
            pyautogui.hotkey('alt', 'n')
            time.sleep(0.2)
            pyautogui.hotkey('ctrl', 'a')
            time.sleep(0.1)
            if has_pyperclip:
                pyperclip.copy(file_path)
                time.sleep(0.1)
                pyautogui.hotkey('ctrl', 'v')
                time.sleep(0.2)
            else:
                pyautogui.hotkey('ctrl', 'a')
                time.sleep(0.1)
                pyautogui.typewrite(file_path, interval=0.01)
                time.sleep(0.2)
            pyautogui.press('enter')
            time.sleep(0.5)
            # Note: Do NOT press Enter again — it would hit the browser page
            # and re-open the file dialog on Claude/Gemini.

        elif system == 'Darwin':
            # macOS: Command+Shift+G opens "Go to folder" in the file dialog
            pyautogui.hotkey('command', 'shift', 'g')
            time.sleep(0.3)
            pyautogui.hotkey('command', 'a')
            if has_pyperclip:
                pyperclip.copy(file_path)
                time.sleep(0.1)
                pyautogui.hotkey('command', 'v')
                time.sleep(0.1)
            else:
                pyautogui.typewrite(file_path, interval=0.01)
                time.sleep(0.1)
            pyautogui.press('enter')
            time.sleep(0.3)
            pyautogui.press('enter')

        else:
            # Linux (GTK/Qt file dialog): type path, then press Enter
            pyautogui.hotkey('ctrl', 'l')  # Open location bar in GTK dialog
            time.sleep(0.2)
            pyautogui.hotkey('ctrl', 'a')
            if has_pyperclip:
                pyperclip.copy(file_path)
                time.sleep(0.1)
                pyautogui.hotkey('ctrl', 'v')
                time.sleep(0.1)
            else:
                pyautogui.typewrite(file_path, interval=0.01)
                time.sleep(0.1)
            pyautogui.press('enter')

        return {'ok': True}

    except ImportError:
        return {
            'ok': False,
            'error': 'pyautogui not installed. Run: pip install pyautogui'
        }
    except Exception as e:
        return {'ok': False, 'error': str(e)}


# ─── Main Loop ────────────────────────────────────────────────────────────────

def main():
    while True:
        msg = read_message()
        if msg is None:
            break

        msg_type = msg.get('type', '')

        if msg_type == 'ping':
            send_message({'type': 'pong', 'version': VERSION})
            continue

        if msg_type == 'convert':
            filename = msg.get('filename', 'document')
            raw_data = msg.get('data', [])
            data = bytes(raw_data)

            try:
                markdown = convert_file(filename, data)
                send_message({'markdown': markdown})
            except Exception as e:
                send_message({'error': str(e), 'trace': traceback.format_exc()})
            continue

        if msg_type == 'save_temp':
            filename = msg.get('filename', 'document.md')
            content = msg.get('content', '')
            try:
                path = save_temp_file(filename, content)
                send_message({'path': path})
            except Exception as e:
                send_message({'error': str(e)})
            continue

        if msg_type == 'delete_temp':
            path = msg.get('path', '')
            ok = delete_temp_file(path)
            send_message({'ok': ok})
            continue
            
        if msg_type == 'press_keys':
            keys = msg.get('keys', [])
            try:
                import pyautogui
                for item in keys:
                    if isinstance(item, str):
                        pyautogui.press(item)
                        time.sleep(0.1)
                    elif isinstance(item, dict):
                        k = item.get('key')
                        wait = item.get('wait', 100)
                        if k:
                            pyautogui.press(k)
                        time.sleep(wait / 1000.0)
                send_message({'ok': True})
            except ImportError:
                send_message({'ok': False, 'error': 'pyautogui not installed'})
            except Exception as e:
                send_message({'ok': False, 'error': str(e)})
            continue

        if msg_type == 'upload_file_auto':
            file_path = msg.get('path', '')
            delay_ms = msg.get('delay_ms', 800)
            result = upload_file_via_dialog(file_path, delay_ms)
            send_message(result)
            continue

        send_message({'error': f'Unknown message type: {msg_type}'})


if __name__ == '__main__':
    main()

