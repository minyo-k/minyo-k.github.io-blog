(() => {
  const script = document.querySelector('script[src$="graph.js"]');
  if (!script) return;
  const root = new URL("../", script.src);
  const asset = new URL("graph.json", script.src);
  const graph = document.getElementById("knowledge-graph");
  const quantum = document.getElementById("quantum-posts");
  const status = document.getElementById("graph-status");
  const svgNS = "http://www.w3.org/2000/svg";

  const svgElement = (name, attributes = {}) => {
    const element = document.createElementNS(svgNS, name);
    for (const [key, value] of Object.entries(attributes)) element.setAttribute(key, value);
    return element;
  };

  function showGraph(data) {
    if (!graph) return;
    const groups = ["topic", "post", "concept"].map(type => data.nodes.filter(node => node.type === type));
    if (!groups[1].length) {
      graph.textContent = "첫 글을 게시하고 개념 태그를 붙이면 연결 그래프가 나타납니다.";
      if (status) status.textContent = "아직 게시된 글이 없습니다.";
      return;
    }

    const height = Math.max(420, Math.max(...groups.map(group => group.length)) * 62 + 80);
    const width = 1100;
    const x = [150, 550, 950];
    const positions = new Map();
    groups.forEach((group, column) => group.forEach((node, index) => {
      positions.set(node.id, { x: x[column], y: (height * (index + 1)) / (group.length + 1) });
    }));

    const svg = svgElement("svg", { viewBox: `0 0 ${width} ${height}`, role: "img", "aria-label": "분야, 글, 개념 태그 사이의 연결" });
    svg.style.height = `${height}px`;
    const lines = [];
    data.links.forEach(link => {
      const source = positions.get(link.source);
      const target = positions.get(link.target);
      if (!source || !target) return;
      const line = svgElement("line", { x1: source.x, y1: source.y, x2: target.x, y2: target.y, class: "graph-edge" });
      svg.append(line);
      lines.push({ line, source: link.source, target: link.target });
    });

    const nodes = [];
    data.nodes.forEach(node => {
      const position = positions.get(node.id);
      if (!position) return;
      const wrapper = node.url ? svgElement("a", { href: new URL(node.url, root).href }) : svgElement("g");
      wrapper.classList.add("graph-node", `graph-${node.type}`);
      wrapper.append(svgElement("circle", { cx: position.x, cy: position.y, r: node.type === "post" ? 8 : 11 }));
      const anchor = node.type === "concept" ? "end" : "start";
      const label = svgElement("text", { x: position.x + (anchor === "end" ? -18 : 18), y: position.y + 5, "text-anchor": anchor });
      label.textContent = node.label.length > 28 ? node.label.slice(0, 27) + "…" : node.label;
      wrapper.append(label);
      const title = svgElement("title");
      title.textContent = node.label;
      wrapper.append(title);
      wrapper.addEventListener("mouseenter", () => {
        lines.forEach(edge => edge.line.classList.toggle("graph-muted", edge.source !== node.id && edge.target !== node.id));
        nodes.forEach(item => item.wrapper.classList.toggle("graph-muted", item.node.id !== node.id && !lines.some(edge => (edge.source === node.id && edge.target === item.node.id) || (edge.target === node.id && edge.source === item.node.id))));
      });
      wrapper.addEventListener("mouseleave", () => {
        lines.forEach(edge => edge.line.classList.remove("graph-muted"));
        nodes.forEach(item => item.wrapper.classList.remove("graph-muted"));
      });
      svg.append(wrapper);
      nodes.push({ node, wrapper });
    });
    graph.replaceChildren(svg);
    if (status) status.textContent = `${groups[1].length}개 글 · ${groups[2].length}개 개념 태그. 점에 마우스를 올리면 직접 연결된 항목이 강조됩니다.`;
  }

  function showQuantum(data) {
    if (!quantum) return;
    const posts = data.posts
      .filter(post => post.tags.some(tag => tag.toLowerCase() === "quantum information"))
      .sort((a, b) => b.date.localeCompare(a.date));
    if (!posts.length) return;
    const list = document.createElement("ul");
    list.className = "quantum-list";
    posts.forEach(post => {
      const item = document.createElement("li");
      const link = document.createElement("a");
      link.href = new URL(post.url, root).href;
      link.textContent = post.title;
      const meta = document.createElement("span");
      meta.textContent = ` · ${post.topic}`;
      item.append(link, meta);
      list.append(item);
    });
    quantum.replaceChildren(list);
  }

  fetch(asset)
    .then(response => {
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      return response.json();
    })
    .then(data => { showGraph(data); showQuantum(data); })
    .catch(() => { if (status) status.textContent = "연결 정보를 불러오지 못했습니다."; });
})();
