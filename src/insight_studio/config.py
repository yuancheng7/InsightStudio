from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional


DEFAULT_DB_NAME = ".insight_studio.json"


@dataclass
class AppConfig:
    """
    Tiny configuration holder for the CLI.

    For now this mostly exists so that future changes do not have to
    thread raw paths around everywhere.
    """

    db_path: Path

    @classmethod
    def from_env(
        cls,
        explicit_path: Optional[Path] = None,
    ) -> "AppConfig":
        if explicit_path is not None:
            return cls(db_path=explicit_path)
        return cls(db_path=Path.home() / DEFAULT_DB_NAME)

