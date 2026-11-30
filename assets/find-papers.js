const input = document.getElementById("paper-filter");
const count = document.getElementById("match-count");
const entries = Array.from(document.querySelectorAll("main h3"), heading => {
  const nodes = [heading];
  let next = heading.nextElementSibling;
  while (next && next.tagName === "P") {
    nodes.push(next);
    next = next.nextElementSibling;
  }
  return {nodes, text: nodes.map(node => node.textContent.toLowerCase()).join(" ")};
});
input.closest("label").hidden = false;
input.addEventListener("input", () => {
  const terms = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  let visible = 0;
  for (const entry of entries) {
    const match = terms.every(term => entry.text.includes(term));
    for (const node of entry.nodes) node.hidden = !match;
    if (match) visible++;
  }
  count.hidden = !terms.length;
  count.textContent = visible + (visible === 1 ? " matching publication" : " matching publications");
});
