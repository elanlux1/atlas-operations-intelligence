import { createServer } from "node:http";
import { renderToStaticMarkup } from "react-dom/server";

const page = "<!doctype html>" + renderToStaticMarkup(
  <html lang="en">
    <head>
      <title>Atlas Operations Intelligence</title>
      <meta name="viewport" content="width=device-width, initial-scale=1" />
      <style>{`
        body { margin:0; color:#132e41; background:#f4f7f8; font:1.1rem/1.6 system-ui }
        main { margin:12vh auto; width:min(88%,44rem) }
        header { font-size:.8rem; font-weight:700; letter-spacing:.13em; color:#00685d }
        h1 { font-size:clamp(2rem,6vw,3.8rem); line-height:1.08; letter-spacing:-.04em }
        section { background:white; border-left:4px solid #08786d; padding:1.5rem }
        p { margin:.5em 0 0 }
      `}</style>
    </head>
    <body><main>
      <header>ATLAS / LOCAL DEMO</header>
      <h1>Operations Intelligence</h1>
      <section>
        <strong>Data access is disabled</strong>
        <p>Search and investigations will remain unavailable until the access controls pass review.</p>
      </section>
      <p><small>Fictional portfolio simulation</small></p>
    </main></body>
  </html>,
);

export function shell() {
  return createServer((request, response) => {
    response.setHeader("Cache-Control", "no-store");
    response.setHeader("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'");
    if (request.method !== "GET" || request.url !== "/") {
      response.writeHead(404).end();
      return;
    }
    response.writeHead(200, {"Content-Type": "text/html; charset=utf-8"}).end(page);
  });
}
