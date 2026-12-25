# Mathematics & Engineering

Quarto로 만든 수학·공학·컴퓨터·물리 블로그입니다.

## 글의 위치

글은 **주된 분야 한 곳**에 둡니다. 수학은 위키처럼 다시 찾아볼 수 있는 글을 쌓고, 공학·컴퓨터·물리는 오래 기억할 핵심 아이디어를 기록합니다.

| 분야 | 글을 저장할 폴더 |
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

예를 들어 `posts/engineering/information-theory/entropy.qmd`에 글을 쓰면 홈에는 발행일순으로, Information Theory 목차에는 해당 분야 글로 나타납니다.

```yaml
---
title: "엔트로피를 다시 보는 법"
date: "2026-12-24"
description: "핵심 질문을 한두 문장으로 적습니다."
categories: [Probability, Analysis, Quantum Information]
---
```

`categories`는 **분야 구분이 아닌 개념 태그**입니다. 같은 개념을 공유하는 글이 Knowledge Graph에서 연결됩니다. 양자정보 글도 가장 적절한 분야 폴더에 두고 `Quantum Information` 태그를 붙이면 양자정보 허브에 함께 표시됩니다. 태그 이름은 같은 표기를 유지해 주세요.

수학 목차는 현재 제목순, 나머지 분야 목차와 홈은 발행일순입니다. 새 글을 추가한 뒤 `quarto render`로 빌드합니다. 그래프 데이터는 빌드 전에 `scripts/build_graph.py`가 자동 생성하며 Python의 `PyYAML` 패키지가 필요합니다.
