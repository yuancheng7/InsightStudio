from pathlib import Path

from insight_studio.store import IdeaStore


def test_store_roundtrip(tmp_path: Path) -> None:
    db = tmp_path / "smoke.json"
    store = IdeaStore(path=db)

    created = store.add_idea("Tiny check", description="just making sure")
    listed = store.list_ideas()

    assert len(listed) == 1
    assert listed[0]["id"] == created["id"]
    assert listed[0]["title"] == "Tiny check"

