export {};

function element<T extends HTMLElement = HTMLElement>(id: string): T {
  const node = document.getElementById(id);
  if (!node) throw new Error("Missing control");
  return node as T;
}

const access = element("access");
const role = element<HTMLSelectElement>("role");
const workspace = element("workspace");
const context = element("context");
const health = element("source-health");
const coverage = element("coverage");
const refresh = element<HTMLButtonElement>("refresh");
const lookup = element("lookup");
const password = element<HTMLInputElement>("password");
const sku = element<HTMLInputElement>("sku");
const login = element<HTMLButtonElement>("login");
const logout = element("logout");
const search = element<HTMLButtonElement>("search");
const store = element("store");
const results = element("results");
const status = element("status");
const pages = element("pages");
const previous = element<HTMLButtonElement>("previous");
const next = element<HTMLButtonElement>("next");
const heading = element("title");
const summary = element("summary");
const returnButton = element("return");
const searchTitle = "Search historical inventory";
const fields = {
  sku_id: "SKU ID",
  store_id: "Store ID",
  system_stock_units: "System stock (units)",
  inventory_snapshot_at: "Snapshot time",
  kind: "Source type",
  source_id: "Source record ID",
};
type Row = Record<keyof typeof fields, string | null>;

let csrf = "";
let generation = 0;
let resultPage = 1;
let admin = false;
let northRole = "";
const shipmentForm = document.getElementById("shipment-form");
const shipmentId = document.querySelector<HTMLInputElement>("#shipment-id");

function clearRows() {
  results.replaceChildren();
  results.classList.remove("compare");
  summary.textContent = "";
  summary.hidden = returnButton.hidden = true;
  heading.textContent = searchTitle;
  pages.hidden = true;
  search.disabled = false;
}

const directory = document.getElementById("directory");
const routes = new Map([
  ["#inventory", "planner"], ["#investigation", "planner"],
  ["#meridian-admin", "admin"], ["#shipments", "coordinator"],
  ["#northstar-admin", "north_admin"],
]);

// Keep the selected screen separate from the verified account in the address bar.
const accountPaths = new Map([
  ["planner", "#planner"], ["admin", "#meridian-admin"],
  ["coordinator", "#coordinator"], ["north_admin", "#northstar-admin"],
]);
const screens = new Set(["#home", "#login", "#about", "#policy", ...routes.keys()]);
function selectedPage() {
  const saved = history.state?.page;
  if (screens.has(saved)) return saved;
  return screens.has(location.hash) ? location.hash : "#home";
}
let page = directory ? selectedPage() : "#home";

function syncAddress(account?: string) {
  if (!directory) return;
  const suffix = account ? accountPaths.get(account) ?? "" : "";
  history.replaceState({page}, "", "/" + suffix);
}

function showDirectoryTitle() {
  const emphasis = document.createElement("em");
  emphasis.textContent = "Intelligence";
  heading.replaceChildren("Operations ", emphasis);
}

function home() {
  return directory && page === "#home";
}

function publicPage() {
  return page === "#about" || page === "#policy";
}

function lock(message: string, allowLogin = true) {
  if (allowLogin) syncAddress();
  generation++;
  csrf = "";
  admin = false;
  northRole = "";
  if (shipmentForm && shipmentId) {
    shipmentForm.hidden = true;
    shipmentId.value = "";
  }
  password.value = sku.value = store.textContent = "";
  clearRows();
  heading.textContent = "Local workspace";
  workspace.textContent = shipmentForm ? "Atlas" : "Meridian";
  context.textContent = "";
  context.hidden = health.hidden = coverage.hidden = refresh.hidden = true;
  health.replaceChildren();
  role.disabled = refresh.disabled = false;
  lookup.hidden = logout.hidden = true;
  access.hidden = !allowLogin;
  login.disabled = false;
  status.textContent = message;
  if (directory) {
    const view = page.slice(1) || "home";
    document.querySelector("main")?.setAttribute("data-view", view);
    element("about-page").hidden = view !== "about";
    element("policy-page").hidden = view !== "policy";
    element("login-link").hidden = false;
    for (const link of document.querySelectorAll<HTMLAnchorElement>("header nav a")) {
      if (link.dataset.page === `#${view}`) link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
    }
    directory.hidden = !home();
    document.title = "Atlas Operations Intelligence";
    if (publicPage()) {
      access.hidden = true;
      workspace.textContent = "Atlas";
      heading.textContent = view === "about" ? "About us" : "Access & data policy";
      document.title = `${heading.textContent} | Atlas`;
      context.textContent = view === "about"
        ? "Atlas helps inventory and shipping teams understand what their records show and where the evidence ends."
        : "How the Atlas demonstration handles accounts, historical records and session data.";
      context.hidden = false;
      return;
    }
    if (home()) {
      access.hidden = true;
      workspace.textContent = "Historical workspace";
      showDirectoryTitle();
      context.textContent = "Choose a workspace to explore historical records or review source files.";
      context.hidden = false;
    } else {
      heading.textContent = "Login";
      const target = routes.get(page);
      if (target) role.value = target;
    }
  }
}

async function request(path: string, body?: object, token = csrf) {
  const response = await fetch(path, {
    method: body ? "POST" : "GET",
    headers: body ? { "content-type": "application/json", "x-csrf-token": token } : {},
    body: body ? JSON.stringify(body) : undefined,
    signal: AbortSignal.timeout(8000), cache: "no-store", redirect: "error",
  });
  if (response.status === 404) return null;
  if (!response.ok) throw new Error("Request failed");
  return response.status === 204 ? true : response.json();
}

type ImportSummary = {
  kind: string;
  imported_at: string;
  rows: number;
  missing_stock: number;
  missing_snapshot: number;
};

const sourceNames = new Map([
  ["proactive_disruption_stock_shortages", "Proactive stock shortages"],
  ["reactive_disruption_stock_shortages", "Reactive stock shortages"],
]);

function importCard(row: ImportSummary) {
  const name = sourceNames.get(row.kind);
  const stamp = new Date(row.imported_at);
  if (!name || Object.keys(row).length !== 5 ||
      typeof row.imported_at !== "string" || !/(Z|[+-]\d\d:\d\d)$/.test(row.imported_at) ||
      !Number.isFinite(stamp.getTime()) || row.rows < 1 ||
      ![row.rows, row.missing_stock, row.missing_snapshot].every(
        count => Number.isSafeInteger(count) && count >= 0 && count <= row.rows)) {
    throw new Error("Invalid source summary");
  }
  const article = document.createElement("article");
  article.dataset.kind = row.kind;
  const badge = document.createElement("p");
  badge.className = "tag";
  badge.textContent = "Historical import";
  const title = document.createElement("h2");
  title.textContent = name;
  const list = document.createElement("dl");
  for (const [field, label] of Object.entries({
    rows: "Imported rows",
    missing_stock: "Missing stock values",
    missing_snapshot: "Missing snapshot times",
    imported_at: "Imported at",
  })) {
    const group = document.createElement("div");
    const term = document.createElement("dt");
    term.textContent = label;
    const value = document.createElement("dd");
    value.dataset.field = field;
    if (field === "imported_at") {
      const time = document.createElement("time");
      time.dateTime = row.imported_at;
      time.textContent = stamp.toISOString().replace("T", " ").replace("Z", " UTC");
      value.append(time);
    } else {
      value.textContent = String(row[field as keyof ImportSummary]);
    }
    group.append(term, value);
    list.append(group);
  }
  article.append(badge, title, list);
  return article;
}

async function loadHealth() {
  if (!admin || !csrf || document.hidden || refresh.disabled) return;
  const current = ++generation;
  refresh.disabled = health.hidden = true;
  health.replaceChildren();
  status.textContent = "Checking historical imports…";
  try {
    const data = await request("/health-summary", {});
    if (current !== generation || document.hidden) return;
    const rows: ImportSummary[] = data?.rows;
    if (!Array.isArray(rows) || rows.length !== sourceNames.size ||
        new Set(rows.map(row => row.kind)).size !== sourceNames.size) {
      throw new Error("Incomplete summary");
    }
    health.replaceChildren(...rows.map(importCard));
    health.hidden = false;
    status.textContent = "Both historical imports verified.";
  } catch {
    if (current === generation) {
      status.textContent = "Import summary unavailable.";
      await revalidate();
    }
  } finally {
    if (current === generation) refresh.disabled = false;
  }
}

refresh.addEventListener("click", () => void loadHealth());

// A response from a previous page, session or query must never restore data.
async function revalidate(afterLogin = false) {
  const current = generation;
  try {
    const session = await request("/session");
    if (current !== generation || document.hidden) return;
    const north = shipmentForm && ["north_admin", "coordinator"].includes(session?.role)
      ? session.role : "";
    const isAdmin = session?.role === "admin" || Boolean(north);
    const scoped = isAdmin ? !session.store : session?.role === undefined && session?.store;
    if (!scoped || !session.csrf || (csrf && (session.csrf !== csrf || isAdmin !== admin || north !== northRole))) {
      lock(csrf ? "Session ended. Sign in again." : "");
      return;
    }
    if (!csrf) {
      const account = session.role ?? "planner";
      if (directory && afterLogin && routes.get(page) !== account) {
        page = Array.from(routes).find(([, name]) => name === account)?.[0] ?? "#home";
        document.querySelector("main")?.setAttribute("data-view", page.slice(1));
      }
      syncAddress(account);
      csrf = session.csrf;
      admin = isAdmin;
      access.hidden = true;
      if (directory) {
        element("login-link").hidden = true;
        if (publicPage()) {
          logout.hidden = false;
          status.textContent = "";
          return;
        }
        const target = routes.get(page);
        if (page === "#login") {
          logout.hidden = false;
          heading.textContent = "Login";
          status.textContent = "You’re signed in. Sign out to change accounts or choose Home to continue.";
          return;
        }
        if (home() || (target && account !== target)) {
          logout.hidden = false;
          directory.hidden = false;
          showDirectoryTitle();
          status.textContent = target ? "Sign out to switch accounts." : "Signed in. Choose your workspace.";
          return;
        }
        directory.hidden = true;
      }
      context.hidden = logout.hidden = false;
      northRole = north;
      if (north && shipmentForm) {
        const summaryOnly = north === "north_admin";
        heading.textContent = summaryOnly ? "Source health" : "Search historical shipments";
        workspace.textContent = summaryOnly ? "Northstar · Source administrator" : "Northstar · Operations coordinator";
        context.textContent = summaryOnly
          ? "Each count describes one historical file. Import times show when Atlas loaded the file."
          : "Calgary AB - DC03 only. Recorded status may differ from current status.";
        heading.focus();
        shipmentForm.hidden = summaryOnly;
        status.textContent = "";
        if (summaryOnly) await loadNorth();
        return;
      }
      if (admin) {
        workspace.textContent = "Meridian · Source administrator";
        heading.textContent = "Source health";
        context.textContent = "Import times show when Atlas loaded each file. Stock snapshots have their own timestamps.";
        coverage.hidden = refresh.hidden = false;
        heading.focus();
        await loadHealth();
        return;
      }
      workspace.textContent = "Meridian · Inventory planner";
      heading.textContent = directory && page === "#investigation" ? "Investigate historical inventory" : searchTitle;
      context.textContent = "System stock reflects the recorded snapshot. Current availability is unknown.";
      if (directory && page === "#investigation") {
        context.textContent = "Search for an exact SKU, then choose Investigate observation. Comparison is available when a second observation exists.";
      }
      store.textContent = session.store;
      lookup.hidden = false;
      status.textContent = "";
      sku.focus();
    }
  } catch {
    if (current === generation) lock("Access check failed. Sign in again.");
  }
}

role.addEventListener("change", () => {
  password.value = "";
  password.focus();
});

access.addEventListener("submit", async event => {
  event.preventDefault();
  if (login.disabled) return;
  const current = ++generation;
  login.disabled = role.disabled = true;
  status.textContent = "Signing in…";
  const credentials = {name: role.value, password: password.value};
  password.value = "";
  try {
    const session = await request("/login", credentials);
    if (current !== generation) return;
    if (session?.csrf) {
      await revalidate(true);
    }
    else lock("Sign-in failed. Check your password and try again.");
  } catch {
    if (current === generation) lock("Sign-in unavailable. Try again later.");
  }
});

logout.addEventListener("click", async () => {
  const token = csrf;
  page = "#home";
  syncAddress();
  lock("Signing out…", false);
  const current = generation;
  const signedOut = await request("/logout", {}, token).catch(() => false);
  if (current === generation) {
    lock(signedOut ? "Signed out." : "Sign-out unconfirmed. Close the private browser session.");
    password.focus();
  }
});

function observation(row: Row, query: string, title?: string) {
  if (row.sku_id !== query || row.store_id !== store.textContent ||
      !row.kind?.trim() || !row.source_id?.trim() ||
      Object.keys(row).length !== Object.keys(fields).length) throw new Error("Unexpected scope");
  const article = document.createElement("article");
  if (title) {
    const heading = document.createElement("h2");
    heading.textContent = title;
    article.append(heading);
  }
  const list = document.createElement("dl");
  for (const key of Object.keys(fields) as (keyof Row)[]) {
    const value = row[key];
    if (value !== null && typeof value !== "string") throw new Error("Invalid observation");
    const group = document.createElement("div");
    const label = document.createElement("dt");
    label.textContent = fields[key];
    const text = document.createElement("dd");
    text.dataset.field = key;
    text.textContent = value?.trim() ? value : "Unknown";
    group.append(label, text);
    list.append(group);
  }
  article.append(list);
  return article;
}

function action(id: string, label: string, row: Row, query: string) {
  const button = document.createElement("button");
  button.type = "button";
  button.id = id;
  button.textContent = label;
  button.addEventListener("click", () => void investigate(row, query, id === "compare"));
  return button;
}

// Scope of the historical demo, independent of the selected quantities.
function reviewLimits() {
  const panel = document.createElement("section");
  panel.id = "review-limits";
  const heading = document.createElement("h2");
  heading.textContent = "What these records can tell you";
  panel.append(heading);
  for (const [label, reason] of [
    ["Shortage risk not evaluated", "No approved rule or live demand coverage is available."],
    ["Replacement receipt unknown", "These records include no linked proof of delivery to the store."],
    ["Transfer recommendation unavailable", "Donor balances and transfer rules are unverified."],
  ]) {
    const line = document.createElement("p");
    const title = document.createElement("strong");
    title.textContent = label;
    line.append(title, reason);
    panel.append(line);
  }
  return panel;
}

function evidenceNote(rows: Row[]) {
  const notes: string[] = [];
  if (rows.some(row => !row.system_stock_units?.trim())) {
    notes.push("Recorded stock is missing for at least one observation.");
  } else if (rows.length === 2) {
    notes.push(rows[0].system_stock_units === rows[1].system_stock_units
      ? "Both observations report the same stock quantity."
      : "The recorded stock quantities differ.");
  }
  if (rows.some(row => !row.inventory_snapshot_at?.trim())) {
    notes.push("At least one snapshot time is unknown.");
  } else if (rows.length === 2 && rows[0].inventory_snapshot_at !== rows[1].inventory_snapshot_at) {
    notes.push("The snapshots were taken at different times.");
  }
  if (rows.length === 2) {
    notes.push("These observations alone cannot establish a discrepancy or its cause.");
  }
  return notes.join(" ");
}

async function investigate(selected: Row, query: string, compare: boolean) {
  if (admin || !csrf || document.hidden) return;
  const current = ++generation;
  const {kind, source_id} = selected;
  clearRows();
  lookup.hidden = true;
  returnButton.hidden = false;
  heading.textContent = compare ? "Compare observations" : "Investigate observation";
  heading.focus();
  status.textContent = "Checking access and loading evidence…";
  try {
    const data = await request("/investigate", {sku: query, kind, source_id, compare});
    if (current !== generation || document.hidden) return;
    if (!data) {
      status.textContent = "No accessible observation.";
      await revalidate();
      return;
    }
    const rows: Row[] = data.rows;
    if (rows.length !== (compare ? 2 : 1) ||
        rows[0].kind !== kind || rows[0].source_id !== source_id ||
        (compare && rows[1].kind === kind && rows[1].source_id === source_id)) {
      throw new Error("Unexpected selection");
    }
    const articles = rows.map((row, i) =>
      observation(row, query, i === 0 ? "Selected observation" : "Other observation"));
    if (!compare && data.more) {
      articles[0].append(action("compare", "Compare observations", rows[0], query));
    }
    summary.textContent = evidenceNote(rows);
    summary.hidden = !summary.textContent;
    results.classList.toggle("compare", compare);
    results.replaceChildren(...articles, reviewLimits());
    status.textContent = compare ? "Two historical observations for the same SKU and store."
      : data.more ? "Another observation is available for comparison."
      : "No additional observation is available for comparison.";
  } catch {
    if (current === generation) {
      status.textContent = "Evidence unavailable. Return to search to try again.";
      await revalidate();
    }
  }
}

async function find(target: number, restoring = false) {
  if (admin || !csrf || search.disabled) return;
  const current = ++generation;
  const query = sku.value.trim();
  clearRows();
  lookup.hidden = false;
  if (!query) {
    status.textContent = "Enter an exact SKU ID.";
    sku.focus();
    return;
  }
  search.disabled = true;
  status.textContent = "Searching historical records…";
  try {
    const data = await request("/search", {sku: query, page: target});
    if (current !== generation || document.hidden) return;
    if (!data || data.rows.length === 0) {
      status.textContent = "No accessible matches.";
      await revalidate();
      return;
    }
    if (data.rows.length !== 1) throw new Error("Unexpected page size");
    const row: Row = data.rows[0];
    const article = observation(row, query);
    const open = action("investigate", "Investigate observation", row, query);
    article.append(open);
    results.replaceChildren(article);
    resultPage = target;
    previous.disabled = resultPage === 1;
    next.disabled = !data.more;
    pages.hidden = previous.disabled && next.disabled;
    const count = data.rows.length;
    status.textContent = `Page ${resultPage} · ${count} historical observation${count === 1 ? "" : "s"}`;
    if (restoring) open.focus();
  } catch {
    if (current === generation) status.textContent = "Search unavailable. Try again later.";
  } finally {
    if (current === generation) search.disabled = false;
  }
}

lookup.addEventListener("submit", event => { event.preventDefault(); void find(1); });
returnButton.addEventListener("click", () => void find(resultPage, true));
previous.addEventListener("click", () => void find(resultPage - 1));
next.addEventListener("click", () => void find(resultPage + 1));
sku.addEventListener("input", () => {
  if (admin || !csrf) return;
  generation++;
  clearRows();
  status.textContent = "";
});

function hide() { lock("", false); }
if (directory) {
  function navigate(next: string) {
    page = next;
    lock("Checking access…", false);
    heading.focus({preventScroll: true});
    window.scrollTo(0, 0);
    void revalidate();
  }
  for (const link of document.querySelectorAll<HTMLAnchorElement>("a[data-page]")) {
    link.addEventListener("click", event => {
      event.preventDefault();
      navigate(link.dataset.page ?? "#home");
    });
  }
  window.addEventListener("hashchange", () => navigate(screens.has(location.hash) ? location.hash : "#home"));
  syncAddress();
  lock("Checking access…", false);
}
window.addEventListener("pagehide", hide);
window.addEventListener("pageshow", () => void revalidate());
document.addEventListener("visibilitychange", () => {
  if (document.hidden) hide();
  else void revalidate();
});
setInterval(() => {
  if (csrf && !document.hidden) void revalidate();
}, 10000);

const shipmentFields = {
  shipment_id: "Shipment ID", origin: "Origin", destination: "Destination",
  shipment_status: "Recorded status", shipment_created_at: "Created (UTC)", service_level: "Service level",
};

async function loadNorth(id?: string) {
  const overview = id === undefined;
  if (!csrf || document.hidden || northRole !== (overview ? "north_admin" : "coordinator")) return;
  const current = ++generation;
  health.replaceChildren();
  results.replaceChildren();
  status.textContent = "Checking historical data…";
  try {
    const data = overview ? await request("/north/summary", {})
      : await request("/north/shipment", {shipment_id: id});
    if (current !== generation || document.hidden) return;
    const rows: Record<string, string>[] = data.rows;
    if (!Array.isArray(rows) || rows.length !== (overview ? 6 : 1)) throw new Error();
    const cards = rows.map(row => {
      if (!overview && (row.origin !== "Calgary AB - DC03" || row.shipment_id !== id)) throw new Error();
      const card = document.createElement("article");
      const title = document.createElement("h2");
      title.textContent = overview ? `${row.kind}.csv` : "Historical shipment";
      const list = document.createElement("dl");
      const labels = overview ? {rows: "Imported rows", imported_at: "Imported at"} : shipmentFields;
      for (const [field, label] of Object.entries(labels)) {
        const group = document.createElement("div");
        const name = document.createElement("dt");
        name.textContent = label;
        const value = document.createElement("dd");
        value.dataset.field = field;
        value.textContent = field === "imported_at" ? new Date(row[field]).toISOString()
          : String(row[field] || "Unknown");
        group.append(name, value);
        list.append(group);
      }
      card.append(title, list);
      return card;
    });
    const target = overview ? health : results;
    target.replaceChildren(...cards);
    target.hidden = false;
    status.textContent = overview ? "Six historical imports verified." : "One historical shipment.";
  } catch {
    if (current === generation) status.textContent = "No accessible result. Check your access and try again.";
  }
}

shipmentForm?.addEventListener("submit", event => {
  event.preventDefault();
  if (shipmentId) void loadNorth(shipmentId.value);
});
shipmentId?.addEventListener("input", () => {
  generation++;
  results.replaceChildren();
  status.textContent = "";
});
