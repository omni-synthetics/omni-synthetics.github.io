// Shared behavior for product pages: gallery, option pills, add to cart.
(function () {
  // Gallery. Photos are listed in data-photos (comma separated, relative to products/img/).
  // Until photos exist, each slot shows a placeholder built from data-emoji and data-captions.
  const g = document.querySelector(".gallery");
  if (g) {
    const photos = (g.dataset.photos || "").split(",").map(s => s.trim()).filter(Boolean);
    const captions = (g.dataset.captions || "").split("|");
    const emoji = g.dataset.emoji;
    const stage = g.querySelector(".stage"), thumbs = g.querySelector(".thumbs");
    const n = Math.max(photos.length, captions.length);
    const slot = i => photos[i]
      ? `<img src="img/${photos[i]}" alt="${captions[i] || ""}">`
      : `<div class="ph"><div class="big">${emoji}</div><div class="cap">Product photography pending legal review</div></div>`;
    function show(i) {
      stage.innerHTML = slot(i) + (captions[i] ? `<div class="label">FIG. ${i + 1} · ${captions[i]}</div>` : "");
      thumbs.querySelectorAll("button").forEach((b, j) => b.classList.toggle("on", i === j));
    }
    for (let i = 0; i < n; i++) {
      const b = document.createElement("button");
      b.setAttribute("aria-label", captions[i] || `Image ${i + 1}`);
      b.innerHTML = photos[i] ? `<img src="img/${photos[i]}" alt="">` : emoji;
      b.onclick = () => show(i);
      thumbs.appendChild(b);
    }
    show(0);
  }

  // Option pills
  document.querySelectorAll(".opt").forEach(o => {
    const label = o.querySelector(".name span");
    o.querySelectorAll(".pills button").forEach(b => b.onclick = () => {
      o.querySelectorAll(".pills button").forEach(x => x.classList.remove("on"));
      b.classList.add("on");
      if (label) label.textContent = b.textContent;
      const note = o.querySelector(".onote");
      if (note) note.textContent = b.dataset.note || "";
    });
  });

  // Add to cart cycles through the page's own lines
  const add = document.querySelector(".add");
  if (add) {
    const lines = JSON.parse(add.dataset.lines || "[]");
    let k = 0;
    add.onclick = () => { add.textContent = lines[k % lines.length]; add.classList.add("done"); k++; };
  }
})();
