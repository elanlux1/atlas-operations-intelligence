import assert from "node:assert/strict";
import { once } from "node:events";
import test from "node:test";
import { shell } from "./server.js";

test("only the static shell is available", async (t) => {
  const server = shell().listen(0, "127.0.0.1");
  t.after(() => { server.close(); });
  await once(server, "listening");
  const address = server.address();
  assert(address && typeof address !== "string");
  const base = `http://127.0.0.1:${address.port}`;
  const home = await fetch(base);
  assert.equal(home.status, 200);
  const html = await home.text();
  assert.match(html, /Data access is disabled/);
  assert.match(html, /Search historical records/);
  assert.match(html, /<fieldset disabled/);
  assert.doesNotMatch(html, /<form|<script/);
  for (const path of ["/search", "/api", "/.env", "/sources", "/?search"]) {
    assert.equal((await fetch(base + path)).status, 404);
  }
  assert.equal((await fetch(base, { method: "POST" })).status, 404);
});

test("search design review cannot submit or disclose records", async () => {
  const { createElement } = await import("react");
  const { renderToStaticMarkup } = await import("react-dom/server");
  const { SearchPreview } = await import("./search-preview.js");
  for (const state of ["closed", "loading", "empty", "unavailable"] as const) {
    const html = renderToStaticMarkup(createElement(SearchPreview, { state }));
    assert.match(html, /<fieldset disabled/);
    assert.match(html, /role="status"/);
    assert.doesNotMatch(html, /<form|<script|href=|<table/);
    if (state === "empty") assert.match(html, /No accessible matches/);
  }
});
