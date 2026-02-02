from app.assets.metadata import add_image_metadata, remove_image_metadata

def test_metadata_add_remove():
    entry = add_image_metadata(
        asset_id="id1",
        relative_path="img.png",
        mime="image/png",
        size=10,
    )

    assert entry["id"] == "id1"

    remove_image_metadata("id1")


def test_remove_nonexistent_id():
    remove_image_metadata("ghost-id")  


def test_metadata_created_on_first_add(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "app.assets.metadata.METADATA_PATH",
        tmp_path / "meta.json"
    )

    add_image_metadata(
        asset_id="1",
        relative_path="a.png",
        mime="image/png",
        size=1,
    )

