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
  input,button,select { font:inherit; border-radius:.45rem; min-height:2.9rem; padding:.65rem 1rem }
  input,select { min-width:0; border:1px solid #728795; color:inherit }
  select { width:100%; margin-bottom:1rem; background:white }
  button { background:#00685d; color:white; border:1px solid #00685d; font-weight:650; cursor:pointer }
  button:hover { background:#004c45 }
  button:disabled { background:#516572; color:white; border-color:#516572; cursor:default }
  button:focus-visible,input:focus-visible,select:focus-visible { outline:3px solid #bd5600; outline-offset:3px }
  #logout,#return { background:transparent; color:#00685d }
  #logout:hover,#return:hover { background:white }
  #return { margin:.6rem 0 }
  #investigate,#compare { margin-top:1.5rem }
  #results.compare { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:1rem }
  #results.compare article { margin-top:0; padding:1.4rem; border-top:4px solid #607c94 }
  #results.compare article:first-child { border-top-color:#08786d }
  #results.compare dl { grid-template-columns:1fr 1fr; gap:1rem }
  #results.compare dl > div:nth-child(n+5) { grid-column:1/-1 }
  #results article h2 { border-bottom:1px solid #cedce4; padding-bottom:.8rem }
  #results article h2 + dl > div:nth-child(3) dd { color:#00685d; font-size:1.6rem; line-height:1.2 }
  #review-limits { grid-column:1/-1; margin-top:1rem; padding:1.25rem; background:#e6eff3;
    border-radius:.9rem }
  #review-limits p { display:grid; grid-template-columns: minmax(0,2fr) minmax(0,3fr); gap:1rem }
  #review-limits strong { color:#153348 }
  #source-health { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,24rem),1fr));
    gap:1rem; margin-top:1.2rem }
  #source-health article { margin:0; border-top:4px solid #08786d; padding:1.4rem }
  #source-health h2 { margin:.3rem 0 1.4rem }
  #source-health .tag { margin:0 }
  #source-health dl { grid-template-columns:repeat(2,minmax(0,1fr)); gap:1rem }
  #source-health dl > div:first-child,#source-health dl > div:last-child { grid-column:1/-1 }
  #source-health dd { font-size:1.55rem }
  #source-health [data-field="rows"] { color:#00685d; font-size:2rem }
  #source-health dl > div:last-child { padding-top:1rem; border-top:1px solid #cedce4 }
  #source-health [data-field="imported_at"] { font-size:1rem }
  #coverage { background:#e6eff3; padding:.5rem 1.25rem; border-radius:.9rem; margin:1rem 0 }
  @media(max-width:44rem) { #review-limits p { grid-template-columns:1fr; gap:.2rem } }
  #summary { padding:1rem; border-left:4px solid #99671a; background:#fff6dd; color:#614216 }
  #title:focus-visible { outline:3px solid #bd5600; outline-offset:3px }
  #status { font-weight:600; color:#144857; margin-top:1rem }
  dl { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:1.3rem; margin:0 }
  dt { color:#415b6e; font-size:.86rem }
  dd { margin:0; font-weight:600; overflow-wrap:anywhere; font-variant-numeric:tabular-nums }
  footer { margin-top:2rem; border-top:1px solid #cddbe2; color:#506677; font-size:.85rem }
  @media(max-width:44rem) { dl { grid-template-columns:1fr 1fr } .controls { grid-template-columns:1fr } }
  @media(max-width:44rem) { #results.compare { grid-template-columns:1fr } }
  @media(max-width:26rem) { dl,#results.compare dl { grid-template-columns:1fr } }
`;

const hosted = process.env.ATLAS_HOSTED === "1";

function Demo() {
  return <html lang="en">
    <head>
      <meta charSet="utf-8" />
      <title>{hosted ? "Atlas Operations Intelligence" : "Meridian | Atlas Operations Intelligence"}</title>
      <meta name="viewport" content="width=device-width, initial-scale=1" />
      <style>{styles}</style>
      <script type="module" src="/client.js" />
    </head>
    <body><main>
      <header>
        <strong>Atlas / Operations Intelligence</strong>
        <button id="logout" type="button" hidden>Sign out</button>
      </header>
      <p className="tag" id="workspace">{hosted ? "Atlas" : "Meridian"}</p>
      <h1 id="title" tabIndex={-1}>Local workspace</h1>
      <p id="context" hidden />
      <button id="return" type="button" hidden>Return to search</button>
      <noscript>Enable JavaScript to sign in to this local simulation.</noscript>
      <form id="access" method="post" autoComplete="off" hidden>
        <h2>Sign in to your local demo</h2>
        <label htmlFor="role">Account</label>
        <select id="role">
          <option value="planner">{hosted && "Meridian · "}Inventory planner</option>
          <option value="admin">{hosted && "Meridian · "}Source administrator</option>
          {hosted && <option value="north_admin">Northstar · Source administrator</option>}
          {hosted && <option value="coordinator">Northstar · Operations coordinator</option>}
        </select>
        <label htmlFor="password">Password</label>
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
      {hosted && <form id="shipment-form" method="post" autoComplete="off" hidden>
        <label htmlFor="shipment-id">Exact shipment ID</label>
        <div className="controls">
          <input id="shipment-id" required maxLength={128} autoComplete="off" spellCheck={false} />
          <button type="submit">Search</button>
        </div>
      </form>}
      <p id="status" role="status" aria-atomic="true">Checking access…</p>
      <section id="source-health" aria-label="Historical imports" hidden />
      <section id="coverage" aria-label="Monitoring and policy" hidden>
        <p><strong>Live monitoring unavailable.</strong> Current stock freshness is unknown.</p>
        <p><strong>Policy unavailable.</strong> No approved freshness or source authority rules are configured.</p>
      </section>
      <button id="refresh" type="button" hidden>Refresh import summary</button>
      <p id="summary" hidden />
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
