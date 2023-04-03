from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable, TypedDict, List, Optional


class IdeaDict(TypedDict):
    id: int
    title: str
    description: str
    tags: List[str]


@dataclass
class Idea:
    id: int
    title: str
    description: str = ""
    tags: List[str] | None = None

    def to_dict(self) -> IdeaDict:
        data: IdeaDict = {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "tags": list(self.tags or []),
        }
        return data


@dataclass
class IdeaStore:
    path: Path

    def _load_raw(self) -> list[IdeaDict]:
        if not self.path.exists():
            return []
        try:
            content = self.path.read_text(encoding="utf-8")
        except OSError:
            return []
        if not content.strip():
            return []
        try:
            data = json.loads(content)
        except json.JSONDecodeError:
            return []
        if not isinstance(data, list):
            return []
        ideas: list[IdeaDict] = []
        for item in data:
            if not isinstance(item, dict):
                continue
            if "id" not in item or "title" not in item:
                continue
            tags = item.get("tags") or []
            if not isinstance(tags, list):
                tags = [str(tags)]
            ideas.append(
                {
                    "id": int(item["id"]),
                    "title": str(item["title"]),
                    "description": str(item.get("description", "")),
                    "tags": [str(t) for t in tags],
                }
            )
        return ideas

    def _dump_raw(self, ideas: Iterable[Idea]) -> None:
        payload = [idea.to_dict() for idea in ideas]
        text = json.dumps(payload, indent=2, ensure_ascii=False)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(text + "\n", encoding="utf-8")

    def _next_id(self, ideas: list[IdeaDict]) -> int:
        if not ideas:
            return 1
        return max(i["id"] for i in ideas) + 1

    def add_idea(
        self,
        title: str,
        description: str = "",
        tags: Optional[Iterable[str]] = None,
    ) -> IdeaDict:
        raw = self._load_raw()
        idea = Idea(
            id=self._next_id(raw),
            title=title,
            description=description,
            tags=list(tags or []),
        )
        all_ideas = [Idea(**r) for r in raw] + [idea]
        self._dump_raw(all_ideas)
        return idea.to_dict()

    def list_ideas(self, tags: Optional[Iterable[str]] = None) -> list[IdeaDict]:
        raw = self._load_raw()
        if tags:
            tag_set = {t.lower() for t in tags}
            return [
                i
                for i in raw
                if tag_set.intersection({t.lower() for t in i.get("tags", [])})
            ]
        return raw

    def search_ideas(self, query: str) -> list[IdeaDict]:
        query_lower = query.lower().strip()
        if not query_lower:
            return []
        raw = self._load_raw()
        results: list[IdeaDict] = []
        for idea in raw:
            haystack = " ".join(
                [
                    idea.get("title", ""),
                    idea.get("description", ""),
                    " ".join(idea.get("tags", [])),
                ]
            ).lower()
            if query_lower in haystack:
                results.append(idea)
        return results

