from starcraft.assets.atlas import MAGIC, Atlas, Page
from starcraft.config import ASSET_DIR


def test_pack_roundtrip(tmp_path):
    pages = [Page("a", b"hello"), Page("b", bytes(range(256)))]
    path = tmp_path / "t.atlas"
    path.write_bytes(Atlas.pack(pages))

    atlas = Atlas.load(path)
    assert atlas.names() == ["a", "b"]
    assert atlas.page("a").data == b"hello"
    assert atlas.page(1).data == bytes(range(256))


def test_payload_is_not_stored_raw(tmp_path):
    data = b"\x89PNG\r\n\x1a\n" + b"x" * 32
    raw = Atlas.pack([Page("p", data)])
    assert raw.startswith(MAGIC)
    assert data not in raw


def test_shipped_ui_atlas_loads():
    atlas = Atlas.load(ASSET_DIR / "sprites" / "ui.atlas")
    assert {"title", "cursor", "button", "minimap_frame"} <= set(atlas.names())
