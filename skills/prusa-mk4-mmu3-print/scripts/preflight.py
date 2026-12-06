"""Read-only inspection of Prusa ASCII/binary G-code and embedded images.

This reports evidence; it does not certify geometry or authorize printing.
Binary format: https://github.com/prusa3d/libbgcode/blob/main/doc/specifications.md
"""
import argparse
import base64
import hashlib
import io
import json
import re
import struct
import zlib
from pathlib import Path
from PIL import Image


def image_info(payload, dimensions, declared_format):
    with Image.open(io.BytesIO(payload)) as image:
        image.load()
        if image.size != dimensions:
            raise ValueError(f"Thumbnail dimensions {image.size} differ from {dimensions}")
        if image.format != declared_format:
            raise ValueError(f"Thumbnail format {image.format} differs from {declared_format}")
        return {"format": image.format, "width": image.width,
                "height": image.height, "bytes": len(payload)}


def binary_info(data):
    if len(data) < 10:
        raise ValueError("Truncated binary header")
    version, checksum = struct.unpack_from("<IH", data, 4)
    if version != 1 or checksum not in (0, 1):
        raise ValueError(f"Unsupported binary version/checksum: {version}/{checksum}")
    offset, images, metadata, unreadable, counts = 10, [], [], [], {}
    has_gcode = False
    while offset < len(data):
        start = offset
        kind, compression, unpacked = struct.unpack_from("<HHI", data, offset)
        offset += 8
        if kind not in range(6) or compression not in range(4):
            raise ValueError("Unknown binary block type/compression")
        packed = unpacked
        if compression:
            packed, = struct.unpack_from("<I", data, offset)
            offset += 4
        param_size = 6 if kind == 5 else 2
        params = data[offset:offset + param_size]
        offset += param_size
        payload = data[offset:offset + packed]
        offset += packed
        if len(params) != param_size or len(payload) != packed:
            raise ValueError("Truncated binary block")
        if checksum:
            expected, = struct.unpack_from("<I", data, offset)
            if zlib.crc32(data[start:offset]) != expected:
                raise ValueError(f"CRC32 mismatch at byte {start}")
            offset += 4
        counts[str(kind)] = counts.get(str(kind), 0) + 1
        if kind == 1:
            has_gcode |= unpacked > 0 and packed > 0
            continue  # MeatPack toolpaths are deliberately not decoded.
        if compression == 1:
            payload = zlib.decompress(payload)
        elif compression in (2, 3):
            unreadable.append({"block_type": kind, "compression": compression})
            continue
        if len(payload) != unpacked:
            raise ValueError("Uncompressed block length mismatch")
        if kind == 5:
            fmt, width, height = struct.unpack("<HHH", params)
            formats = {0: "PNG", 1: "JPEG", 2: "QOI"}
            if fmt not in formats:
                raise ValueError("Unknown thumbnail format")
            images.append(image_info(payload, (width, height), formats[fmt]))
        elif params == b"\x00\x00":
            metadata.append(payload.decode("utf-8"))
        else:
            unreadable.append({"block_type": kind, "encoding": params.hex()})
    if offset != len(data):
        raise ValueError("Trailing or incomplete binary data")
    if not has_gcode:
        raise ValueError("Binary file contains no nonempty G-code block")
    return images, "\n".join(metadata), counts, unreadable


def ascii_info(data):
    text = data.decode("utf-8-sig")
    images = []
    pattern = r"^; thumbnail(_QOI|_JPG)? begin (\d+)x(\d+) (\d+)\r?\n(.*?)^; thumbnail(_QOI|_JPG)? end[ \t]*\r?$"
    for match in re.finditer(pattern, text, re.M | re.S):
        suffix, width, height, size, body, closing_suffix = match.groups()
        if suffix != closing_suffix:
            raise ValueError("Thumbnail opening/closing format mismatch")
        encoded = "".join(line.removeprefix(";").strip() for line in body.splitlines())
        if len(encoded) != int(size):
            raise ValueError("Thumbnail base64 length mismatch")
        payload = base64.b64decode(encoded, validate=True)
        fmt = {None: "PNG", "_QOI": "QOI", "_JPG": "JPEG"}[suffix]
        images.append(image_info(payload, (int(width), int(height)), fmt))
    if len(images) != len(re.findall(r"^; thumbnail(?:_QOI|_JPG)? begin ", text, re.M)):
        raise ValueError("Malformed/incomplete thumbnail block")
    return images, text


def inspect(path):
    data = path.read_bytes()
    binary = data.startswith(b"GCDE")
    blocks, unreadable = {}, []
    if binary:
        images, text, blocks, unreadable = binary_info(data)
    else:
        images, text = ascii_info(data)
    settings = dict(re.findall(r"^[ \t]*;?[ \t]*([^=\r\n]+?)[ \t]*=[ \t]*(.*?)[ \t]*\r?$", text, re.M))
    keys = ["printer_model", "printer_settings_id", "filament_type", "filament_settings_id",
            "nozzle_diameter", "layer_height", "filament used [g]", "filament used [mm]",
            "perimeters", "support_material", "thumbnails"]
    # Include metadata spelling variants instead of inventing missing values.
    evidence = {k: v for k, v in settings.items()
                if k in keys or k.startswith("filament used") or "print time" in k}
    return {"file": str(path.resolve()), "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data), "binary": binary, "thumbnails": images,
            "has_png": any(i["format"] == "PNG" for i in images),
            "has_qoi": any(i["format"] == "QOI" for i in images),
            "settings_evidence": evidence, "binary_block_counts": blocks,
            "unreadable_metadata": unreadable,
            "tool_commands": None if binary else sorted(set(
                int(t) for t in re.findall(r"^T(\d+)\b", text, re.M))),
            "toolpath_decoded": not binary,
            "note": "Read-only evidence. Geometry, material mapping and print approval require separate checks."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--require-png", action="store_true")
    parser.add_argument("--require-qoi", action="store_true")
    args = parser.parse_args()
    try:
        result = inspect(args.file)
        missing = [fmt for fmt, required in [("png", args.require_png), ("qoi", args.require_qoi)]
                   if required and not result["has_" + fmt]]
        result["missing_required_thumbnails"] = missing
        print(json.dumps(result, indent=2))
        return 2 if missing else 0
    except (OSError, ValueError, struct.error, zlib.error, UnicodeError) as error:
        print(json.dumps({"error": str(error)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
