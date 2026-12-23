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
  assert.match(await home.text(), /Data access is disabled/);
  for (const path of ["/api", "/.env", "/sources", "/?search"]) {
    assert.equal((await fetch(base + path)).status, 404);
  }
  assert.equal((await fetch(base, { method: "POST" })).status, 404);
});
