import { SearchPreview } from "./search-preview.js";
import { createServer } from "node:http";
import { renderToStaticMarkup } from "react-dom/server";

const page = "<!doctype html>" + renderToStaticMarkup(
  <html lang="en">
    <head>
      <title>Atlas Operations Intelligence</title>
      <meta name="viewport" content="width=device-width, initial-scale=1" />
      <style>{`
        * { box-sizing:border-box }
        body { margin:0; color:#153348; background:#f3f6f8; font:1rem/1.55 system-ui }
        main { margin:clamp(2rem,9vh,7rem) auto; width:min(90%,60rem) }
        header { font-size:.8rem; font-weight:750; letter-spacing:.12em; color:#00685d }
        h1 { font-size:clamp(2rem,6vw,3.5rem); margin:.5em 0 .25em; letter-spacing:-.04em }
        [role=status] { border-left:4px solid #ac680d; padding:.75rem 1rem; background:#fff4db; color:#654110 }
        fieldset { margin:2rem 0 1rem; min-width:0; padding:1.5rem; border:1px solid #cddbe2;
          border-radius:.8rem; background:white; display:grid; gap:1rem;
          grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr)); align-items:end }
        legend { font-weight:700; padding:0 .4rem }
        label { font-size:.9rem; font-weight:600; min-width:0 }
        input,select,button { width:100%; height:3rem; margin-top:.4rem; border:1px solid #b1c3ce;
          background:#eef3f6; color:#344f61; border-radius:.4rem; padding:.6rem; font:inherit; opacity:1 }
        button { background:#47686b; color:white; font-weight:700; cursor:not-allowed }
        footer { margin-top:3rem; border-top:1px solid #cddbe2; padding-top:1rem; color:#486172 }
      `}</style>
    </head>
    <body><SearchPreview state="closed" /></body>
  </html>,
);

export function shell() {
  return createServer((request, response) => {
    response.setHeader("Cache-Control", "no-store");
    response.setHeader("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'none'; frame-ancestors 'none'");
    if (request.method !== "GET" || request.url !== "/") {
      response.writeHead(404).end();
      return;
    }
    response.writeHead(200, {"Content-Type": "text/html; charset=utf-8"}).end(page);
  });
}
