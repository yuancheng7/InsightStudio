from __future__ import annotations

from typing import Iterable


def format_tags(tags: Iterable[str] | None) -> str:
    items = [t for t in (tags or []) if t]
    if not items:
        return "-"
    return ", ".join(sorted(set(items), key=str.lower))

