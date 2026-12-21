"""Inspect PNG structure and bounded text metadata without decoding image pixels."""

import struct
import zlib

SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_TEXT_BYTES = 1_000_000
TEXT_CHUNKS = {b"tEXt", b"zTXt", b"iTXt"}


def inflate_text(data: bytes) -> bytes:
    """Reject incomplete, trailing or oversized compressed metadata."""
    decoder = zlib.decompressobj()
    result = decoder.decompress(data, MAX_TEXT_BYTES + 1)
    if len(result) > MAX_TEXT_BYTES or not decoder.eof or decoder.unused_data:
        raise ValueError("Invalid or oversized compressed text")
    return result


def read_text(kind: bytes, data: bytes) -> str:
    keyword, separator, rest = data.partition(b"\0")
    if not separator or not 1 <= len(keyword) <= 79:
        raise ValueError("Invalid PNG text keyword")
    if kind == b"tEXt":
        value = rest.decode("latin-1")
    elif kind == b"zTXt":
        if not rest or rest[0] != 0:
            raise ValueError("Invalid PNG compression method")
        value = inflate_text(rest[1:]).decode("latin-1")
    else:
        if len(rest) < 2 or rest[0] not in (0, 1) or rest[1] != 0:
            raise ValueError("Invalid international PNG text")
        flag = rest[0]
        language, separator, rest = rest[2:].partition(b"\0")
        if not separator:
            raise ValueError("Invalid PNG language tag")
        translated, separator, rest = rest.partition(b"\0")
        if not separator:
            raise ValueError("Invalid PNG translated keyword")
        value = "\n".join([
            language.decode("ascii"),
            translated.decode("utf-8"),
            (inflate_text(rest) if flag else rest).decode("utf-8"),
        ])
    if len(value) > MAX_TEXT_BYTES:
        raise ValueError("Oversized PNG text")
    return keyword.decode("latin-1") + "\n" + value


def inspect_png(data: bytes) -> dict:
    """Return dimensions, text and opaque metadata kinds for the caller to review."""
    if not data.startswith(SIGNATURE):
        raise ValueError("Invalid PNG signature")
    offset = len(SIGNATURE)
    dimensions = None
    text = []
    opaque = set()
    saw_idat = False
    text_bytes = 0
    chunks = 0
    while offset + 12 <= len(data):
        chunks += 1
        if chunks > 10000:
            raise ValueError("Too many PNG chunks")
        size = struct.unpack_from(">I", data, offset)[0]
        kind = data[offset + 4:offset + 8]
        end = offset + 12 + size
        if end > len(data) or not all(65 <= c <= 90 or 97 <= c <= 122 for c in kind):
            raise ValueError("Invalid PNG chunk")
        payload = data[offset + 8:end - 4]
        crc = struct.unpack_from(">I", data, end - 4)[0]
        if zlib.crc32(kind + payload) & 0xffffffff != crc:
            raise ValueError("Invalid PNG checksum")
        if dimensions is None:
            if kind != b"IHDR" or size != 13:
                raise ValueError("Invalid PNG header")
            dimensions = struct.unpack_from(">II", payload)
            if not all(dimensions):
                raise ValueError("Invalid PNG dimensions")
        elif kind == b"IHDR":
            raise ValueError("Duplicate PNG header")
        if kind in TEXT_CHUNKS:
            value = read_text(kind, payload)
            text_bytes += len(value)
            if text_bytes > MAX_TEXT_BYTES:
                raise ValueError("Oversized PNG metadata")
            text.append((kind.decode("ascii"), value))
        elif kind == b"IDAT":
            saw_idat = True
        elif kind == b"IEND":
            if size or end != len(data) or not saw_idat:
                raise ValueError("Invalid PNG ending")
            return {"dimensions": dimensions, "text": text, "opaque": sorted(opaque)}
        elif kind != b"IHDR" and kind[0] & 32:
            # Ancillary chunks may hold metadata, including EXIF and ICC profiles.
            opaque.add(kind.decode("ascii"))
        offset = end
    raise ValueError("Missing PNG ending")
