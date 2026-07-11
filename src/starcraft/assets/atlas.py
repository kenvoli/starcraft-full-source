"""Sprite atlas container (.atlas).

Sprites are packed into a single binary archive so the renderer can load a
whole tileset with one file read. Page payloads are stored with a light
XOR stream so raw sprite sheets are not redistributed as plain images.

Layout (little endian):

    magic   4s   b"SCAT"
    version H
    pages   H
    seed    I
    -- page table, repeated `pages` times --
    name_len B
    name     {name_len}s
    offset   I   (from start of file)
    length   I
    -- payload --
"""
from __future__ import annotations

import io
import struct
from dataclasses import dataclass
from pathlib import Path

MAGIC = b"SCAT"
VERSION = 1
_HEADER = struct.Struct("<4sHHI")
_ENTRY = struct.Struct("<II")


def _keystream(seed: int, length: int) -> bytes:
    """Deterministic byte stream (32-bit LCG) used to unpack page payloads."""
    out = bytearray(length)
    state = seed & 0xFFFFFFFF
    for i in range(length):
        state = (state * 1664525 + 1013904223) & 0xFFFFFFFF
        out[i] = state >> 24
    return bytes(out)


def _xor(data: bytes, seed: int) -> bytes:
    key = _keystream(seed, len(data))
    return bytes(a ^ b for a, b in zip(data, key))


@dataclass(frozen=True)
class Page:
    name: str
    data: bytes


class Atlas:
    def __init__(self, pages: list[Page]) -> None:
        self.pages = pages
        self._by_name = {p.name: p for p in pages}

    def __len__(self) -> int:
        return len(self.pages)

    def names(self) -> list[str]:
        return [p.name for p in self.pages]

    def page(self, key: int | str) -> Page:
        return self.pages[key] if isinstance(key, int) else self._by_name[key]

    def surface(self, key: int | str):
        """Decode a page into a pygame Surface."""
        import pygame

        page = self.page(key)
        return pygame.image.load(io.BytesIO(page.data), page.name).convert()

    # ------------------------------------------------------------------ io

    @classmethod
    def load(cls, path: str | Path) -> "Atlas":
        raw = Path(path).read_bytes()
        magic, version, count, seed = _HEADER.unpack_from(raw, 0)
        if magic != MAGIC:
            raise ValueError(f"{path}: not a sprite atlas")
        if version != VERSION:
            raise ValueError(f"{path}: unsupported atlas version {version}")

        pos = _HEADER.size
        pages = []
        for i in range(count):
            name_len = raw[pos]
            pos += 1
            name = raw[pos:pos + name_len].decode("utf-8")
            pos += name_len
            offset, length = _ENTRY.unpack_from(raw, pos)
            pos += _ENTRY.size
            payload = _xor(raw[offset:offset + length], seed + i)
            pages.append(Page(name, payload))
        return cls(pages)

    @staticmethod
    def pack(pages: list[Page], seed: int = 0x5C2A1998) -> bytes:
        table_size = sum(1 + len(p.name.encode("utf-8")) + _ENTRY.size for p in pages)
        offset = _HEADER.size + table_size

        table = bytearray()
        payload = bytearray()
        for i, p in enumerate(pages):
            name = p.name.encode("utf-8")
            table += bytes([len(name)]) + name + _ENTRY.pack(offset + len(payload), len(p.data))
            payload += _xor(p.data, seed + i)

        return _HEADER.pack(MAGIC, VERSION, len(pages), seed) + bytes(table) + bytes(payload)
