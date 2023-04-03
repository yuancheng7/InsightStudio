from pathlib import Path

from insight_studio.store import IdeaStore


def test_add_and_list(tmp_path: Path) -> None:
    db = tmp_path / "ideas.json"
    store = IdeaStore(path=db)

    first = store.add_idea("First idea", tags=["cli"])
    second = store.add_idea("Second idea", description="something", tags=["cli", "web"])

    all_ideas = store.list_ideas()
    assert len(all_ideas) == 2
    assert all_ideas[0]["id"] == first["id"]
    assert all_ideas[1]["id"] == second["id"]


def test_search(tmp_path: Path) -> None:
    db = tmp_path / "ideas.json"
    store = IdeaStore(path=db)

    store.add_idea("CLI helper", description="capture random project ideas", tags=["tool"])
    store.add_idea("Another thing", description="totally different", tags=["misc"])

    matches = store.search_ideas("project")
    assert len(matches) == 1
    assert matches[0]["title"] == "CLI helper"

