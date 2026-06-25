#!/usr/bin/env python3
"""Generate PNG icons for Doc2MD extension.
Works on Windows, macOS, Linux.
Tries: rsvg-convert -> cairosvg -> ImageMagick -> pure-Python fallback.
"""

import os, sys, struct, zlib, tempfile

# ─── SVG source (128x128) ─────────────────────────────────────────────────────
SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#362a1e"/>
      <stop offset="100%" stop-color="#18120d"/>
    </linearGradient>
  </defs>
  <rect width="128" height="128" rx="28" fill="url(#bg)"/>
  <rect x="29" y="23" width="54" height="68" rx="7" fill="white" opacity="0.12"/>
  <rect x="26" y="20" width="54" height="68" rx="7" fill="white" opacity="0.95"/>
  <rect x="36" y="34" width="34" height="4" rx="2" fill="#caa88a" opacity="0.8"/>
  <rect x="36" y="44" width="34" height="4" rx="2" fill="#caa88a" opacity="0.6"/>
  <rect x="36" y="54" width="24" height="4" rx="2" fill="#caa88a" opacity="0.4"/>
  <circle cx="88" cy="88" r="28" fill="#d49725"/>
  <path d="M78 88 h18 M90 80 l8 8 -8 8" stroke="white" stroke-width="4.5"
        stroke-linecap="round" stroke-linejoin="round" fill="none"/>
  <rect x="26" y="72" width="26" height="16" rx="3" fill="#d49725" opacity="0.9"/>
  <text x="39" y="84" font-family="monospace" font-size="8" font-weight="bold"
        fill="#18120d" text-anchor="middle">MD</text>
</svg>'''

os.makedirs('icons', exist_ok=True)

# Write SVG to temp file (cross-platform)
with tempfile.NamedTemporaryFile(suffix='.svg', delete=False, mode='w') as tf:
    tf.write(SVG)
    tmp_svg = tf.name


def make_png_fallback(size):
    """Pure-Python PNG: solid rounded-corner square with accent gradient."""
    corner = max(2, size // 5)
    r0, g0, b0 = 74, 122, 224   # top-left  #4a7ae0
    r1, g1, b1 = 123, 94, 167   # bot-right #7b5ea7
    rows = []
    for y in range(size):
        row = b'\x00'
        for x in range(size):
            # Rounded corner masking
            masked = False
            corners = [
                (corner,        corner),
                (size-corner-1, corner),
                (corner,        size-corner-1),
                (size-corner-1, size-corner-1),
            ]
            for cx, cy in corners:
                if x <= cx + corner and y <= cy + corner:
                    dist = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                    if dist > corner and (x < corner or x >= size - corner or
                                         y < corner or y >= size - corner):
                        masked = True
                        break
            if masked:
                row += b'\x00\x00\x00'
            else:
                t = (x + y) / (2 * size)
                rp = int(r0 + (r1 - r0) * t)
                gp = int(g0 + (g1 - g0) * t)
                bp = int(b0 + (b1 - b0) * t)
                row += bytes([rp, gp, bp])
        rows.append(row)

    def chunk(name, data):
        crc_val = zlib.crc32(name + data) & 0xffffffff
        return struct.pack('>I', len(data)) + name + data + struct.pack('>I', crc_val)

    ihdr = struct.pack('>IIBBBBB', size, size, 8, 2, 0, 0, 0)
    idat = zlib.compress(b''.join(rows))
    return (b'\x89PNG\r\n\x1a\n' +
            chunk(b'IHDR', ihdr) +
            chunk(b'IDAT', idat) +
            chunk(b'IEND', b''))


for size in [16, 32, 48, 128]:
    out = f'icons/icon{size}.png'
    ok = False

    if not ok:
        try:
            import subprocess
            subprocess.run(
                ['rsvg-convert', '-w', str(size), '-h', str(size), tmp_svg, '-o', out],
                check=True, capture_output=True
            )
            print(f'OK {out} (rsvg-convert)')
            ok = True
        except Exception:
            pass

    if not ok:
        try:
            import cairosvg  # pip install cairosvg
            cairosvg.svg2png(url=tmp_svg, write_to=out,
                             output_width=size, output_height=size)
            print(f'OK {out} (cairosvg)')
            ok = True
        except Exception:
            pass

    if not ok:
        try:
            import subprocess
            # Try 'magick' (ImageMagick 7) then 'convert' (IM 6)
            for cmd in ['magick', 'convert']:
                try:
                    subprocess.run(
                        [cmd, '-background', 'none', '-resize',
                         f'{size}x{size}', tmp_svg, out],
                        check=True, capture_output=True
                    )
                    print(f'OK {out} (ImageMagick: {cmd})')
                    ok = True
                    break
                except Exception:
                    pass
        except Exception:
            pass

    if not ok:
        with open(out, 'wb') as f:
            f.write(make_png_fallback(size))
        print(f'OK {out} (pure-Python fallback)')

try:
    os.unlink(tmp_svg)
except Exception:
    pass

print('\nAll icons generated successfully in icons/')
