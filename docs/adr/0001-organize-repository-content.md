# 0001: Organize repository content

- **Status:** Accepted
- **Date:** 2026-12-01

## Context

This repository contains standalone command-line scripts. Each script needs documentation and a dedicated test file. Contributors need predictable locations for those files and a place to find the reasons behind significant design decisions.

## Decision

Keep scripts at the repository root. Use the same `snake_case` name for each script and its companion files in `docs/scripts/` and `tests/`, with a `test_` prefix on the test file. Use the root README as the script index and `CONTRIBUTING.md` as the guide to the current layout.

Keep significant technical and structural decisions in `docs/adr/`. Put routine implementation rationale in each script's documentation and keep the licensing rationale in `docs/licensing.md`, where readers can find it alongside the README's link to the license.

## Consequences

Root-level scripts are visible from the repository landing page and keep commands short, for example `uv run csv_to_markdown.py`. Dedicated directories group the companion files by purpose, and the shared name makes them easy to match. Keeping script documentation in `docs/scripts/` also gives it a predictable location alongside repository-wide documentation.

A `scripts/` directory would keep the root easier to scan as the collection grows, at the cost of an extra path component in every command. The root layout suits a small collection and can be revisited if the number of scripts makes navigation difficult.
