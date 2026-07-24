#!/usr/bin/env python3
"""
Resolve which connected skills a task needs, given one or more starting
skill names. Walks references/skill_map.json breadth-first and stops if it
revisits a node, so a cycle in the graph can't cause infinite expansion.

Usage:
    python check_deps.py db-query
    python check_deps.py db-query sql-formatter

Prints one resolved skill name per line, in the order discovered, excluding
the skills you passed in (since Claude already knows it needs those).
"""
import json
import sys
from pathlib import Path


def load_graph():
    map_path = Path(__file__).parent.parent / "references" / "skill_map.json"
    with open(map_path, "r", encoding="utf-8") as f:
        return json.load(f)["skills"]


def resolve(start_skills, graph):
    seen = set(start_skills)
    queue = list(start_skills)
    resolved = []

    while queue:
        current = queue.pop(0)
        entry = graph.get(current)
        if entry is None:
            continue
        for child in entry.get("connects_to", []):
            if child in seen:
                continue  # already visited — prevents cycles from looping forever
            seen.add(child)
            resolved.append(child)
            queue.append(child)

    return resolved


def main():
    if len(sys.argv) < 2:
        print("Usage: check_deps.py <skill-name> [skill-name ...]", file=sys.stderr)
        sys.exit(1)

    start_skills = sys.argv[1:]
    graph = load_graph()

    unknown = [s for s in start_skills if s not in graph]
    if unknown:
        print(f"Warning: not in skill_map.json (skipping): {', '.join(unknown)}", file=sys.stderr)

    resolved = resolve(start_skills, graph)

    if not resolved:
        print("No additional connected skills found.")
        return

    for skill in resolved:
        intent = graph.get(skill, {}).get("intent", "")
        print(f"{skill} - {intent}" if intent else skill)


if __name__ == "__main__":
    main()
