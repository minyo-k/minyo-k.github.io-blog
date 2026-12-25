"""Build the static post/concept index used by the graph and quantum hub."""

from __future__ import annotations

import json
from datetime import date
from html import escape
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "posts"
OUTPUT = ROOT / "assets" / "graph.json"
HOME = ROOT / "_includes" / "home.html"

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

FIELDS = {
    "mathematics": ("Mathematics", "mathematics.html"),
    "engineering": ("Engineering", "engineering.html"),
    "computer": ("Computer", "computer.html"),
    "physics": ("Physics", "physics.html"),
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


def home_html(posts: list[dict]) -> str:
    posts = sorted(posts, key=lambda post: (post["date"], post["url"]), reverse=True)
    lines = ['<div class="home-layout">', '<section class="home-posts" aria-label="Posts">']

    for post in posts:
        title = escape(post["title"])
        url = escape(post["url"], quote=True)
        date_value = escape(post["date"], quote=True)
        try:
            date_label = date.fromisoformat(post["date"]).strftime("%b %d, %Y")
        except ValueError:
            date_label = post["date"]
        lines.extend([
            '<article class="home-post">',
            f'<time datetime="{date_value}">{escape(date_label)}</time>',
            '<div class="home-post-content">',
            f'<h2><a href="{url}">{title}</a></h2>',
        ])
        if post["description"]:
            lines.append(f'<p class="home-summary">{escape(post["description"])}</p>')
        if post["tags"]:
            lines.append('<div class="home-tags">')
            for tag in post["tags"]:
                lines.append(f'<span>{escape(tag)}</span>')
            lines.append('</div>')
        lines.extend(['</div>', '</article>'])

    lines.extend(['</section>', '<aside class="home-categories" aria-label="Categories">', '<h2>Categories</h2>'])
    lines.append(f'<a class="category-all" href="index.html">All <span>({len(posts)})</span></a>')
    for slug, (label, url) in FIELDS.items():
        field_posts = [post for post in posts if post["field"] == slug]
        lines.append('<div class="category-group">')
        lines.append(f'<a class="category-field" href="{url}">{escape(label)} <span>({len(field_posts)})</span></a>')
        if slug != "computer":
            lines.append('<ul>')
            for key, (topic_label, topic_url) in TOPICS.items():
                if key.startswith(slug + "/"):
                    count = sum(post["topic_key"] == key for post in posts)
                    lines.append(f'<li><a href="{topic_url}">{escape(topic_label)} <span>({count})</span></a></li>')
            lines.append('</ul>')
        lines.append('</div>')
    quantum_count = sum(
        any(tag.casefold() == "quantum information" for tag in post["tags"])
        for post in posts
    )
    lines.append('<div class="category-group">')
    lines.append(
        f'<a class="category-field" href="quantum-information.html">'
        f'Quantum Information <span>({quantum_count})</span></a>'
    )
    lines.append('</div>')
    lines.extend(['</aside>', '</div>'])
    return "\n".join(lines) + "\n"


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

        posts.append({
            "title": title,
            "url": url,
            "field": topic.split("/")[0],
            "topic": topic_title,
            "topic_key": topic,
            "date": str(metadata.get("date", "")),
            "description": str(metadata.get("description", "")),
            "tags": tags,
        })

    OUTPUT.write_text(
        json.dumps({"nodes": list(nodes.values()), "links": links, "posts": posts}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    HOME.write_text(home_html(posts), encoding="utf-8")


if __name__ == "__main__":
    main()
