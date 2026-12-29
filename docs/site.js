const $ = s => document.querySelector(s), carton = $(".carton");
if (carton) {
  let t;
  const print = () => { carton.classList.remove("printing"); void carton.offsetWidth; carton.classList.add("printing"); };
  for (const k of ["b", "m", "p"]) $("#i-" + k).addEventListener("input", ev => {
    $("#o-" + k).textContent = ev.target.value.toUpperCase();
    clearTimeout(t); t = setTimeout(print, 350);
  });
  print();
}
const chips = document.querySelectorAll(".chips button");
if (chips.length) {
  const show = id => {
    if (![...chips].some(c => c.dataset.f === id)) id = "";
    chips.forEach(c => c.setAttribute("aria-pressed", c.dataset.f === id));
    document.querySelectorAll("[data-range]").forEach(r => r.hidden = id !== "" && r.dataset.range !== id);
  };
  chips.forEach(c => c.onclick = () => { history.replaceState(null, "", c.dataset.f ? "#" + c.dataset.f : location.pathname); show(c.dataset.f); });
  addEventListener("hashchange", () => show(location.hash.slice(1)));
  show(location.hash.slice(1));
}
const form = $("#enq");
if (form) {
  const select = $("#machine"), wanted = new URLSearchParams(location.search).get("machine");
  if ([...select.options].some(o => o.value === wanted)) select.value = wanted;
  form.onsubmit = ev => {
    ev.preventDefault();
    const { n, m } = form.elements;
    const text = `Hi Trumark, I am ${n.value}. Machine: ${select.selectedOptions[0].text}. ${m.value}`;
    location.href = "https://wa.me/917977232678?text=" + encodeURIComponent(text);
  };
}
