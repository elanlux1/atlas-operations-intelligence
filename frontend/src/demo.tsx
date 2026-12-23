import { renderToStaticMarkup } from "react-dom/server";

const styles = `
  * { box-sizing:border-box }
  [hidden] { display:none !important }
  body { margin:0; color:#153348; background:#f3f6f8; font:1rem/1.55 system-ui,sans-serif }
  main { width:min(91%,60rem); margin:0 auto 4rem }
  header,footer,nav { display:flex; flex-wrap:wrap; gap:1rem; align-items:center;
    justify-content:space-between; padding:1.2rem 0 }
  header { border-bottom:1px solid #cddbe2 }
  header strong,.tag { color:#00685d; text-transform:uppercase; font-weight:750;
    font-size:.8rem; letter-spacing:.12em }
  .tag { margin:clamp(2rem,7vh,5rem) 0 .4rem }
  h1 { font-size:clamp(2rem,6vw,3.3rem); margin:0; line-height:1.12; letter-spacing:-.04em }
  h2 { font-size:1.2rem; margin:0 0 1rem; overflow-wrap:anywhere }
  p { color:#415b6e; margin:.75rem 0 }
  form,article { padding:clamp(1rem,4vw,2rem); background:white; border:1px solid #cedce4;
    border-radius:.9rem; margin-top:1.4rem; box-shadow:0 4px 12px #16354a06 }
  form { border-top:4px solid #08786d }
  label { display:block; font-size:.92rem; font-weight:650; margin-bottom:.4rem }
  .controls { display:grid; grid-template-columns:1fr auto; gap:.75rem }
  input,button { font:inherit; border-radius:.45rem; min-height:2.9rem; padding:.65rem 1rem }
  input { min-width:0; border:1px solid #728795; color:inherit }
  button { background:#00685d; color:white; border:1px solid #00685d; font-weight:650; cursor:pointer }
  button:hover { background:#004c45 }
  button:disabled { background:#516572; color:white; border-color:#516572; cursor:default }
  button:focus-visible,input:focus-visible { outline:3px solid #bd5600; outline-offset:3px }
  #logout { background:transparent; color:#00685d }
  #logout:hover { background:white }
  #status { font-weight:600; color:#144857; margin-top:1rem }
  dl { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:1.3rem; margin:0 }
  dt { color:#415b6e; font-size:.86rem }
  dd { margin:0; font-weight:600; overflow-wrap:anywhere; font-variant-numeric:tabular-nums }
  footer { margin-top:2rem; border-top:1px solid #cddbe2; color:#506677; font-size:.85rem }
  @media(max-width:44rem) { dl { grid-template-columns:1fr 1fr } .controls { grid-template-columns:1fr } }
  @media(max-width:26rem) { dl { grid-template-columns:1fr } }
`;

function Demo() {
  return <html lang="en">
    <head>
      <meta charSet="utf-8" />
      <title>Inventory search | Atlas Operations Intelligence</title>
      <meta name="viewport" content="width=device-width, initial-scale=1" />
      <style>{styles}</style>
      <script type="module" src="/client.js" />
    </head>
    <body><main>
      <header>
        <strong>Atlas / Operations Intelligence</strong>
        <button id="logout" type="button" hidden>Sign out</button>
      </header>
      <p className="tag">Meridian · Inventory planner</p>
      <h1>Search historical inventory</h1>
      <p>System stock reflects the recorded snapshot. Current availability is unknown.</p>
      <noscript>Enable JavaScript to sign in to this local simulation.</noscript>
      <form id="access" method="post" autoComplete="off" hidden>
        <h2>Sign in to your local demo</h2>
        <label htmlFor="password">Planner password</label>
        <div className="controls">
          <input id="password" type="password" maxLength={512} required autoComplete="off" />
          <button type="submit" id="login">Sign in</button>
        </div>
      </form>
      <form id="lookup" method="post" autoComplete="off" hidden>
        <h2>Assigned store · <span id="store" /></h2>
        <label htmlFor="sku">Exact SKU ID</label>
        <div className="controls">
          <input id="sku" required maxLength={128} autoComplete="off" autoCapitalize="none" spellCheck={false} />
          <button type="submit" id="search">Search</button>
        </div>
      </form>
      <p id="status" role="status" aria-atomic="true">Checking access…</p>
      <section id="results" aria-label="Historical observations" />
      <nav id="pages" aria-label="Result pages" hidden>
        <button type="button" id="previous">Previous</button>
        <button type="button" id="next">Next</button>
      </nav>
      <footer><span>Local simulation · Fictional portfolio</span><span>Read-only historical data</span></footer>
    </main></body>
  </html>;
}

process.stdout.write(`<!doctype html>${renderToStaticMarkup(<Demo />)}`);
