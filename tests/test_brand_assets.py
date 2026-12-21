"""Check the dimensions and structure of the monochrome draft assets."""

import struct
import xml.etree.ElementTree as ET
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "brand-drafts"
SVG = "{http://www.w3.org/2000/svg}"


def test_vector_assets_have_square_viewboxes_and_paths():
    for name in ("mark.svg", "favicon.svg", "icon-taskrudder.svg", "icon-ads-audit.svg"):
        root = ET.parse(ASSETS / name).getroot()
        assert root.tag == SVG + "svg"
        assert root.attrib["viewBox"] == "0 0 32 32"
        assert root.findall(SVG + "path")


def test_preview_dimensions_and_size():
    for name, dimensions in (
        ("social-one.png", (1280, 640)),
        ("social-two.png", (1280, 640)),
        ("social-three.png", (1280, 640)),
        ("banner-1500x500.png", (1500, 500)),
    ):
        data = (ASSETS / name).read_bytes()
        assert data[:8] == b"\x89PNG\r\n\x1a\n"
        assert data[12:16] == b"IHDR"
        assert struct.unpack(">II", data[16:24]) == dimensions
        assert len(data) < 1_000_000
