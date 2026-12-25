"""Build the static post/concept index used by the graph and quantum hub."""

from __future__ import annotations

import json
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "posts"
OUTPUT = ROOT / "assets" / "graph.json"

TOPICS = {
    "mathematics/linear-algebra": ("Linear Algebra", "fields/mathematics/linear-algebra.html"),
    "mathematics/group-theory": ("Group Theory", "fields/mathematics/group-theory.html"),
    "mathematics/probability": ("Probability", "fields/mathematics/probability.html"),
    "mathematics/analysis": ("Analysis", "fields/mathematics/analysis.html"),
    "mathematics/topology-geometry": ("Topology & Geometry", "fields/mathematics/topology-geometry.html"),
    "engineering/information-theory": ("Information Theory", "fields/engineering/information-theory.html"),
    "engineering/coding-theory": ("Coding Theory", "fields/engineering/coding-theory.html"),
    "engineering/wave": ("Wave", "fields/engineering/wave.html"),
    "computer": ("Computer", "computer.html"),
    "physics/classical-mechanics": ("Classical Mechanics", "fields/physics/classical-mechanics.html"),
    "physics/electromagnetism": ("Electromagnetism", "fields/physics/electromagnetism.html"),
}


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    _, metadata, *_ = text.split("---\n", 2)
    return yaml.safe_load(metadata) or {}


def as_list(value: object) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    return [str(item) for item in value] if isinstance(value, list) else []


def main() -> None:
    nodes: dict[str, dict] = {}
    links: list[dict[str, str]] = []
    posts: list[dict] = []

    for path in sorted(POSTS.rglob("*.qmd")):
        relative = path.relative_to(POSTS)
        topic = "/".join(relative.parts[:-1])
        if topic not in TOPICS:
            continue
        metadata = front_matter(path)
        if metadata.get("draft", False) or not metadata.get("title"):
            continue

        title = str(metadata["title"])
        tags = as_list(metadata.get("categories"))
        url = "posts/" + relative.with_suffix(".html").as_posix()
        post_id = "post:" + relative.as_posix()
        topic_id = "topic:" + topic
        topic_title, topic_url = TOPICS[topic]

        nodes[topic_id] = {"id": topic_id, "label": topic_title, "type": "topic", "url": topic_url}
        nodes[post_id] = {"id": post_id, "label": title, "type": "post", "url": url}
        links.append({"source": topic_id, "target": post_id})

        for tag in tags:
            tag = tag.strip()
            if not tag:
                continue
            tag_id = "concept:" + tag.casefold()
            nodes.setdefault(tag_id, {"id": tag_id, "label": tag, "type": "concept"})
            links.append({"source": post_id, "target": tag_id})

        posts.append({"title": title, "url": url, "topic": topic_title, "date": str(metadata.get("date", "")), "tags": tags})

    OUTPUT.write_text(
        json.dumps({"nodes": list(nodes.values()), "links": links, "posts": posts}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
