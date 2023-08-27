import argparse

from pathlib import Path

from .config import AppConfig
from .formatting import format_tags
from .store import IdeaStore


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="insight-studio",
        description="Lightweight idea scratchpad for solo projects.",
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=Path.home() / ".insight_studio.json",
        help="Path to the ideas database file.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new idea.")
    add_parser.add_argument("title", help="Short title for the idea.")
    add_parser.add_argument(
        "-d",
        "--description",
        default="",
        help="Optional longer description for the idea.",
    )
    add_parser.add_argument(
        "-t",
        "--tag",
        action="append",
        default=[],
        help="Tag for the idea, can be given multiple times.",
    )

    list_parser = subparsers.add_parser("list", help="List stored ideas.")
    list_parser.add_argument(
        "-t",
        "--tag",
        action="append",
        default=[],
        help="Filter by tag, can be given multiple times.",
    )

    search_parser = subparsers.add_parser("search", help="Search ideas.")
    search_parser.add_argument(
        "query",
        help="Text to search for in titles, descriptions and tags.",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    config = AppConfig.from_env(explicit_path=args.db)
    store = IdeaStore(path=config.db_path)

    if args.command == "add":
        idea = store.add_idea(
            title=args.title,
            description=args.description,
            tags=args.tag,
        )
        print(f"Saved idea #{idea['id']}: {idea['title']}")
        return 0

    if args.command == "list":
        ideas = store.list_ideas(tags=args.tag or None)
        if not ideas:
            print("No ideas yet.")
            return 0
        for idea in ideas:
            tags = format_tags(idea.get("tags", []))
            print(f"[{idea['id']}] {idea['title']} [{tags}]")
        return 0

    if args.command == "search":
        ideas = store.search_ideas(args.query)
        if not ideas:
            print("No ideas matched your query.")
            return 0
        for idea in ideas:
            tags = format_tags(idea.get("tags", []))
            print(f"[{idea['id']}] {idea['title']} [{tags}]")
        return 0

    parser.error("Unknown command")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
