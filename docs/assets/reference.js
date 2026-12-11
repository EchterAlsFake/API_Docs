const byId = (id) => document.getElementById(id);
const theme = byId("theme");
function applyTheme(value) {
  document.documentElement.dataset.theme = value;
  theme.title = "Color theme: " + value;
  theme.setAttribute("aria-label", theme.title + ". Change theme");
}
try {
  applyTheme(localStorage.getItem("docs-theme") || "system");
} catch {
  applyTheme("system");
}
theme.onclick = () => {
  const choices = ["system", "light", "dark"];
  const value =
    choices[
      (choices.indexOf(document.documentElement.dataset.theme) + 1) %
        choices.length
    ];
  applyTheme(value);
  try {
    localStorage.setItem("docs-theme", value);
  } catch {}
};

function followFragment() {
  const key = location.hash.slice(1);
  const aliases = JSON.parse(byId("aliases").textContent);
  if (Object.hasOwn(aliases, key)) {
    location.replace(aliases[key]);
    return;
  }
  const target = byId(key);
  if (target?.matches("details")) target.open = true;
}
followFragment();
window.addEventListener("hashchange", followFragment);

async function copyCode(button) {
  const code = button.closest(".code-window")?.querySelector("pre code");
  if (!code) return;
  try {
    await navigator.clipboard.writeText(code.textContent);
    button.textContent = "Copied";
    byId("status").textContent = "Copied to clipboard";
  } catch {
    const range = document.createRange();
    range.selectNodeContents(code);
    const selection = getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    button.textContent = "Selected";
    byId("status").textContent =
      "Clipboard unavailable. Copy the selected text manually.";
  }
  setTimeout(() => {
    button.textContent = "Copy";
  }, 1600);
}

const filter = byId("filter");
if (filter) {
  const buttons = [...byId("filters").querySelectorAll("button")];
  const rows = [...document.querySelectorAll(".row")];
  let kind = "All packages";
  function update() {
    let count = 0;
    const query = filter.value.trim().toLowerCase();
    for (const row of rows) {
      row.hidden =
        !(kind === "All packages" || row.dataset.kind === kind) ||
        !row.dataset.search.toLowerCase().includes(query);
      if (!row.hidden) count++;
    }
    byId("count").textContent =
      count + (count === 1 ? " package" : " packages");
    byId("empty").hidden = count > 0;
    buttons.forEach((b) =>
      b.setAttribute("aria-pressed", String(b.textContent === kind)),
    );
  }
  buttons.forEach(
    (b) =>
      (b.onclick = () => {
        kind = b.textContent;
        update();
      }),
  );
  filter.oninput = update;
  byId("reset").onclick = () => {
    kind = "All packages";
    filter.value = "";
    update();
    filter.focus();
  };
}
const dialog = byId("searchDialog");
const results = byId("results");
const query = byId("query");
let index;
function showResults() {
  const words = query.value.trim().toLowerCase().split(/\s+/);
  results.replaceChildren();
  if (!query.value.trim()) {
    results.textContent = "Type a package name, topic, or Python method.";
    return;
  }
  const matches = index.filter(([title, context]) =>
    words.every((w) => (title + " " + context).toLowerCase().includes(w)),
  );
  matches.sort(
    (a, b) =>
      Number(b[0].toLowerCase() === words.join(" ")) -
      Number(a[0].toLowerCase() === words.join(" ")),
  );
  for (const [title, context, url] of matches.slice(0, 30)) {
    const a = document.createElement("a");
    a.href = url;
    a.textContent = title;
    a.onclick = () => dialog.close();
    const sub = document.createElement("small");
    sub.textContent = context;
    a.append(sub);
    results.append(a);
  }
  if (!matches.length)
    results.textContent =
      "No matches. Try a package name or a shorter method name.";
}
async function openSearch() {
  if (!dialog.open) dialog.showModal();
  query.focus();
  if (!index) {
    results.textContent = "Loading documentation index…";
    try {
      const response = await fetch("/assets/search.json");
      if (!response.ok) throw Error();
      index = await response.json();
    } catch {
      results.textContent = "Search is unavailable. ";
      const retry = document.createElement("button");
      retry.textContent = "Try again";
      retry.onclick = openSearch;
      results.append(retry);
      return;
    }
  }
  showResults();
}
byId("openSearch").onclick = openSearch;
query.oninput = () => {
  if (index) showResults();
};
query.onkeydown = (event) => {
  if (event.key === "ArrowDown") {
    event.preventDefault();
    results.querySelector("a")?.focus();
  }
  if (event.key === "Enter") results.querySelector("a")?.click();
};
document.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    openSearch();
  }
});
if (/Mac|iPhone|iPad/.test(navigator.platform))
  byId("openSearch").querySelector("kbd").textContent = "⌘ K";

// Keep the native disclosure usable when scripts are unavailable.
const mobileTopics = document.querySelector(".mobiletopics");
if (mobileTopics) {
  const trigger = mobileTopics.querySelector("summary");
  const drawer = document.createElement("dialog");
  drawer.className = "drawer";
  drawer.setAttribute("aria-label", "Browse topics");
  const close = document.createElement("button");
  close.textContent = "Close";
  close.onclick = () => drawer.close();
  drawer.append(close, mobileTopics.querySelector("nav"));
  document.body.append(drawer);
  trigger.setAttribute("aria-haspopup", "dialog");
  trigger.onclick = (event) => {
    event.preventDefault();
    drawer.showModal();
  };
  drawer.addEventListener("close", () => trigger.focus());
  matchMedia("(min-width: 761px)").addEventListener("change", (event) => {
    if (event.matches && drawer.open) drawer.close();
  });
}
