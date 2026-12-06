"""Local T3 adapter: retain the exact upstream mesh, use a fixed-height canvas."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("input", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
if args.output.suffix.lower() != ".html":
    parser.error("Output must be an HTML file")
subprocess.run([sys.executable, "-X", "utf8", str(Path(__file__).with_name("render.py")),
                str(args.input), str(args.output), "--json"], check=True)
html = args.output.read_text(encoding="utf-8")
old = "canvas.width=window.innerWidth;canvas.height=window.innerHeight;"
if old not in html:
    raise SystemExit("Upstream viewer changed: inspect sizing before adapting")
html = html.replace(old, "canvas.width=canvas.clientWidth;canvas.height=canvas.clientHeight;")
# Upstream WebGL2 takes a fallback shader with position-based normals. Use
# WebGL1 + the derivatives extension for the intended flat surface shading.
html = html.replace("canvas.getContext('webgl2')||canvas.getContext('webgl')",
                    "canvas.getContext('webgl')")
html = html.replace("rotX=-1.1,rotY=0.5,zoom=1", "rotX=-0.65,rotY=0.35,zoom=1")
html = html.replace("rotX=-1.1;rotY=0.5;zoom=1;", "rotX=-0.65;rotY=0.35;zoom=1;")
html = re.sub(r"body\{[^}]*\}", "body{margin:0;color:var(--foreground);font-family:var(--font-sans)}", html, count=1)
html = html.replace("canvas{display:block}",
                    "canvas{display:block;width:100%;height:480px;border-radius:var(--radius)}")
html = html.replace("<body>", '<body><main style="position:relative">', 1)
html = html.replace("</body>", "</main></body>", 1)
args.output.write_text(html, encoding="utf-8")
