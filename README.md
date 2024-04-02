# Insight Studio

Small command line scratchpad for capturing and searching personal project ideas.

This is intentionally tiny and opinionated: it is aimed at a single developer
who wants a durable place to write down ideas without having to open a full
note taking app.

## Usage

The CLI is not published anywhere. From the repository root you can roughly do:

```bash
python -m insight_studio.cli add "Build a silly bot" -t bot -t experiment
python -m insight_studio.cli list --tag bot
python -m insight_studio.cli search "silly"
```

Ideas are stored as JSON in a single file (by default `~/.insight_studio.json`).

If you want the data somewhere else you can point the CLI at
a different file:

```bash
python -m insight_studio.cli --db /tmp/ideas.json list
```

## Future tweaks

This is intentionally minimal for now. If it turns out to be useful
in day to day work, the next things to explore would probably be:

- a quick `summary` command to display counts grouped by tag
- a way to archive ideas that are no longer interesting without deleting them
