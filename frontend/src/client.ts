export {};

function element<T extends HTMLElement = HTMLElement>(id: string): T {
  const node = document.getElementById(id);
  if (!node) throw new Error("Missing control");
  return node as T;
}

const access = element("access");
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
let page = 1;

function clearRows() {
  results.replaceChildren();
  pages.hidden = true;
  search.disabled = false;
}

function lock(message: string, allowLogin = true) {
  generation++;
  csrf = "";
  password.value = sku.value = store.textContent = "";
  clearRows();
  lookup.hidden = logout.hidden = true;
  access.hidden = !allowLogin;
  login.disabled = false;
  status.textContent = message;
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

// A response from a previous page, session or query must never restore data.
async function revalidate() {
  const current = generation;
  try {
    const session = await request("/session");
    if (current !== generation || document.hidden) return;
    if (!session?.store || !session.csrf || (csrf && session.csrf !== csrf)) {
      lock(csrf ? "Session ended. Sign in again." : "");
      return;
    }
    if (!csrf) {
      csrf = session.csrf;
      store.textContent = session.store;
      access.hidden = true;
      lookup.hidden = logout.hidden = false;
      status.textContent = "";
      sku.focus();
    }
  } catch {
    if (current === generation) lock("Access check failed. Sign in again.");
  }
}

access.addEventListener("submit", async event => {
  event.preventDefault();
  if (login.disabled) return;
  const current = ++generation;
  login.disabled = true;
  status.textContent = "Signing in…";
  const credentials = {name: "planner", password: password.value};
  password.value = "";
  try {
    const session = await request("/login", credentials);
    if (current !== generation) return;
    if (session?.csrf) await revalidate();
    else lock("Sign-in failed. Check your password and try again.");
  } catch {
    if (current === generation) lock("Sign-in unavailable. Try again later.");
  }
});

logout.addEventListener("click", async () => {
  const token = csrf;
  lock("Signing out…", false);
  const current = generation;
  const signedOut = await request("/logout", {}, token).catch(() => false);
  if (current === generation) {
    lock(signedOut ? "Signed out." : "Sign-out unconfirmed. Close the private browser session.");
    password.focus();
  }
});

function observation(row: Row, query: string) {
  if (row.sku_id !== query || row.store_id !== store.textContent ||
      Object.keys(row).length !== Object.keys(fields).length) throw new Error("Unexpected scope");
  const article = document.createElement("article");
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

async function find(target: number) {
  if (!csrf || search.disabled) return;
  const current = ++generation;
  const query = sku.value.trim();
  clearRows();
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
    results.replaceChildren(...data.rows.map((row: Row) => observation(row, query)));
    page = target;
    previous.disabled = page === 1;
    next.disabled = !data.more;
    pages.hidden = previous.disabled && next.disabled;
    const count = data.rows.length;
    status.textContent = `Page ${page} · ${count} historical observation${count === 1 ? "" : "s"}`;
  } catch {
    if (current === generation) status.textContent = "Search unavailable. Try again later.";
  } finally {
    if (current === generation) search.disabled = false;
  }
}

lookup.addEventListener("submit", event => { event.preventDefault(); void find(1); });
previous.addEventListener("click", () => void find(page - 1));
next.addEventListener("click", () => void find(page + 1));
sku.addEventListener("input", () => {
  generation++;
  clearRows();
  status.textContent = "";
});

function hide() { lock("", false); }
window.addEventListener("pagehide", hide);
window.addEventListener("pageshow", () => void revalidate());
document.addEventListener("visibilitychange", () => {
  if (document.hidden) hide();
  else void revalidate();
});
setInterval(() => {
  if (csrf && !document.hidden) void revalidate();
}, 10000);
