# Mathematics & Engineering

Quarto source for the Mathematics & Engineering blog.

## Post locations

Put each post in one primary field folder. The homepage lists all posts by publication date. Field pages list the posts in their corresponding folders.

| Field | Folder |
| --- | --- |
| Linear Algebra | `posts/mathematics/linear-algebra/` |
| Group Theory | `posts/mathematics/group-theory/` |
| Probability | `posts/mathematics/probability/` |
| Analysis | `posts/mathematics/analysis/` |
| Topology & Geometry | `posts/mathematics/topology-geometry/` |
| Information Theory | `posts/engineering/information-theory/` |
| Coding Theory | `posts/engineering/coding-theory/` |
| Wave | `posts/engineering/wave/` |
| Computer | `posts/computer/` |
| Classical Mechanics | `posts/physics/classical-mechanics/` |
| Electromagnetism | `posts/physics/electromagnetism/` |

For example, a post at `posts/engineering/information-theory/entropy.qmd` appears on the homepage and on the Information Theory page.

```yaml
---
title: "Entropy and convexity"
date: "2026-12-24"
description: "A short summary of the post."
categories: [Probability, Analysis, Quantum Information]
---
```

`categories` contains concept tags, not field names. Posts with shared tags connect in the Knowledge Graph. Add `Quantum Information` to a post in any field to show it on the Quantum Information page. Use consistent tag names.

In an Engineering post, link to a Mathematics concept post in the body using a descriptive link label, for example `[Compactness](../../mathematics/analysis/compactness.qmd)`. The rendered post automatically collects these links in a small **The Mathematics behind:** box at the bottom. Repeated links to the same concept appear once. The box is omitted until the post links to a Mathematics concept post. Links to Mathematics field landing pages and concept tags do not populate the box.

Mathematics field pages sort posts by title. Other field pages and the homepage sort posts by publication date. Run `quarto render` to build the site. The pre-render script generates the homepage and graph data, and requires Python with `PyYAML`.
