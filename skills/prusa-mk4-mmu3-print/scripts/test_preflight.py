"""Run with Python + Pillow; all fixtures are temporary and contain no print job."""
import base64
import io
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

from PIL import Image

import preflight


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def images(self):
        for fmt, size in [("PNG", (380, 285)), ("QOI", (313, 173))]:
            data = io.BytesIO()
            Image.new("RGB", size, (50, 100, 150)).save(data, format=fmt)
            yield fmt, size, data.getvalue()

    def binary(self, include_gcode=True):
        data = b"GCDE" + struct.pack("<IH", 1, 1)
        for fmt, (width, height), image in self.images():
            block = struct.pack("<HHIHHH", 5, 0, len(image),
                                {"PNG": 0, "QOI": 2}[fmt], width, height) + image
            data += block + struct.pack("<I", zlib.crc32(block))
        if include_gcode:
            payload = b"G1 X1 Y1\n"
            block = struct.pack("<HHIH", 1, 0, len(payload), 0) + payload
            data += block + struct.pack("<I", zlib.crc32(block))
        return data

    def test_decodes_real_images_in_ascii_and_binary(self):
        text = "; printer_model = MK4ISMMU3\n; filament_type = PLA\nT0\n"
        for fmt, (width, height), image in self.images():
            tag = "thumbnail" + ("_QOI" if fmt == "QOI" else "")
            encoded = base64.b64encode(image).decode()
            text += f"; {tag} begin {width}x{height} {len(encoded)}\n; {encoded}\n; {tag} end\n"
        for name, data in [("test.gcode", text.encode()), ("test.bgcode", self.binary())]:
            path = self.root / name
            path.write_bytes(data)
            result = preflight.inspect(path)
            self.assertTrue(result["has_png"] and result["has_qoi"])
            self.assertEqual([(i["width"], i["height"]) for i in result["thumbnails"]],
                             [(380, 285), (313, 173)])
            self.assertEqual(path.read_bytes(), data)

    def test_settings_are_not_thumbnail_payloads(self):
        path = self.root / "missing.gcode"
        path.write_text("; thumbnails = 380x285/PNG\n; printer_model = MK4ISMMU3\nT0\n")
        result = preflight.inspect(path)
        self.assertEqual(result["thumbnails"], [])
        self.assertEqual(result["settings_evidence"]["printer_model"], "MK4ISMMU3")
        self.assertEqual(result["tool_commands"], [0])
        cli = subprocess.run([sys.executable, str(Path(preflight.__file__)), str(path),
                              "--require-png"], capture_output=True, text=True)
        self.assertEqual(cli.returncode, 2)

    def test_rejects_thumbnail_only_binary(self):
        path = self.root / "images-only.bgcode"
        path.write_bytes(self.binary(include_gcode=False))
        cli = subprocess.run([sys.executable, str(Path(preflight.__file__)), str(path),
                              "--require-png", "--require-qoi"], capture_output=True, text=True)
        self.assertEqual(cli.returncode, 1)
        self.assertIn("no nonempty G-code block", cli.stdout)

    def test_rejects_corrupted_binary_and_mismatched_image_dimensions(self):
        path = self.root / "bad.bgcode"
        data = bytearray(self.binary())
        data[30] ^= 1
        path.write_bytes(data)
        with self.assertRaisesRegex(ValueError, "CRC32"):
            preflight.inspect(path)
        fmt, size, image = next(self.images())
        with self.assertRaisesRegex(ValueError, "dimensions"):
            preflight.image_info(image, (1, 1), fmt)


if __name__ == "__main__":
    unittest.main()
