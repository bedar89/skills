"""Exercise the local T3 CLI adapter and verify its embedded mesh payload."""
import base64
import re
import struct
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from _3mf_reader import read_stl


def test_t3_viewer_preserves_every_triangle(tmp_path):
    source = ROOT / "tests" / "fixtures" / "cube.stl"
    output = tmp_path / "viewer.html"
    subprocess.run([sys.executable, str(ROOT / "scripts" / "render_t3.py"),
                    str(source), str(output)], check=True, capture_output=True)
    html = output.read_text(encoding="utf-8")
    blob = base64.b64decode(re.search(r'const BLOB_B64="([^"]+)"', html).group(1))
    count_vertices, count_triangles = struct.unpack_from("<II", blob)
    vertices = np.frombuffer(blob, "<f4", count=count_vertices * 3, offset=8).reshape(-1, 3)
    faces = np.frombuffer(blob, "<u4", count=count_triangles * 3,
                          offset=8 + count_vertices * 12).reshape(-1, 3)
    np.testing.assert_array_equal(vertices[faces], read_stl(str(source))[0])
    assert "canvas.width=canvas.clientWidth;canvas.height=canvas.clientHeight" in html
    assert "height:480px" in html
    assert "src=\"http" not in html


@pytest.mark.parametrize("utf8_mode", ["utf8=0", "utf8=1"])
def test_unicode_filename_in_both_parent_encoding_modes(tmp_path, utf8_mode):
    source = tmp_path / "model-\u0101.stl"
    source.write_bytes((ROOT / "tests" / "fixtures" / "cube.stl").read_bytes())
    output = tmp_path / "viewer.html"
    subprocess.run([sys.executable, "-X", utf8_mode,
                    str(ROOT / "scripts" / "render_t3.py"), str(source), str(output)],
                   check=True, capture_output=True)
    assert f"<title>{source.stem}</title>" in output.read_text(encoding="utf-8")
