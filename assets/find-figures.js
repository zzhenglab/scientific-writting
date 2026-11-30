(() => {
  const form = document.querySelector(".figure-search");
  if (!form) return;
  const input = form.querySelector("input");
  const scope = form.querySelector("select");
  const count = form.querySelector("output");
  const sections = Array.from(document.querySelectorAll(".source-group"));
  const cards = Array.from(document.querySelectorAll(".reference-figure"));
  const text = new Map(cards.map(card => [card, (card.dataset.search + " " + card.textContent).toLowerCase()]));
  function filter() {
    const terms = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    let shown = 0;
    for (const card of cards) {
      const match = terms.every(term => text.get(card).includes(term))
        && (!scope || !scope.value || card.dataset.medium === scope.value);
      card.hidden = !match;
      if (match) shown++;
    }
    for (const group of sections) group.hidden = !group.querySelector(".reference-figure:not([hidden])");
    count.value = shown + (shown === 1 ? " example" : " examples");
  }
  form.hidden = false;
  input.addEventListener("input", filter);
  if (scope) scope.addEventListener("change", filter);
  filter();
})();
