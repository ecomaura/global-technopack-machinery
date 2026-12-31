const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
if ("IntersectionObserver" in window) {
  document.documentElement.classList.add("js");
  const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } }));
  $$(".rv").forEach(el => io.observe(el));
}
const header = $("header"), nav = $("#nav"), burger = $(".burger"), dd = $(".dd"), ddb = $(".ddb");
const onScroll = () => header.classList.toggle("scrolled", scrollY > 10);
addEventListener("scroll", onScroll, { passive: true }); onScroll();
const menu = open => { nav.classList.toggle("open", open); burger.setAttribute("aria-expanded", open); };
burger.onclick = () => menu(!nav.classList.contains("open"));
ddb.onclick = () => ddb.setAttribute("aria-expanded", dd.classList.toggle("open"));
addEventListener("keydown", e => { if (e.key === "Escape") { menu(false); dd.classList.remove("open"); } });
nav.addEventListener("click", e => { if (e.target.closest("a")) menu(false); });
const track = $(".track");
if (track) for (const [sel, dir] of [[".prev", -1], [".next", 1]]) $(sel).onclick = () => track.scrollBy({ left: dir * track.firstElementChild.offsetWidth, behavior: "smooth" });
const q = $("#q");
if (q) {
  let range = "";
  const apply = () => {
    let shown = 0;
    $$("[data-range]").forEach(c => { c.hidden = !((!range || c.dataset.range === range) && c.textContent.toLowerCase().includes(q.value.trim().toLowerCase())); if (!c.hidden) shown++; });
    $$(".chips button").forEach(b => b.setAttribute("aria-pressed", b.dataset.f === range));
    $("#none").hidden = shown > 0;
  };
  const fromHash = () => {
    const h = location.hash.slice(1);
    range = $$(".chips button").some(b => b.dataset.f === h) ? h : "";
    if (h === "search") q.focus();
    apply();
  };
  $$(".chips button").forEach(b => b.onclick = () => { range = b.dataset.f; apply(); });
  q.oninput = apply; addEventListener("hashchange", fromHash); fromHash();
}
const id = new URLSearchParams(location.search).get("machine");
const hit = id && $$("#machine option").find(o => o.dataset.id === id);
if (hit) hit.selected = true;
$$("form[data-wa]").forEach(f => f.onsubmit = e => {
  e.preventDefault();
  const lines = [...new FormData(f)].filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`);
  location.href = "https://wa.me/917977232678?text=" + encodeURIComponent("Hi Global Technopack, I have an enquiry.\n" + lines.join("\n"));
});
$$(".thumbs button").forEach(b => b.onclick = () => {
  b.closest(".photos").querySelector(".ph img").src = b.firstElementChild.src;
  $$(".thumbs button").forEach(x => x.setAttribute("aria-pressed", x === b));
});
