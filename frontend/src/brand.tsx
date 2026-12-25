export function Masthead() {
  return <>
    <a className="brand" href="/" data-page="#home" aria-label="Atlas home">
      <svg viewBox="0 0 44 44" width="40" height="40" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.5">
        <circle cx="22" cy="22" r="20" strokeWidth=".8" />
        <path d="M7 34 22 5l15 29M13 34l9-18 9 18M13 26h18M22 1v6" />
      </svg>Atlas
    </a>
    <nav aria-label="Main"><a href="/" data-page="#home">Home</a><a href="/" data-page="#about">About us</a><a href="/" data-page="#policy">Policy</a></nav>
    <a href="/" data-page="#login" id="login-link">Login <span aria-hidden="true">↗</span></a>
  </>;
}

export function Globe() {
  return <svg className="globe" viewBox="0 0 480 360" aria-hidden="true" fill="none" stroke="currentColor">
    <g transform="translate(246 180)">
      <circle r="167" strokeOpacity=".32" />
      <circle r="160" strokeDasharray="1 6" strokeWidth="4" />
      <path d="M-225 0h450M0-180v360" strokeOpacity=".35" />
      <g transform="rotate(23)" strokeWidth=".7">
        <circle r="137" />
        {Array.from({length: 11}, (_,i) => i+1).map(n =>
          <g key={n} opacity=".58">
            <ellipse rx={137*Math.sin(n*Math.PI/24)} ry="137" />
            <path d={`M-${Math.sqrt(137**2-(n*12)**2)} ${n*12}h${2*Math.sqrt(137**2-(n*12)**2)}`} />
            <path d={`M-${Math.sqrt(137**2-(n*12)**2)} -${n*12}h${2*Math.sqrt(137**2-(n*12)**2)}`} />
          </g>)}
        <path d="M-137 0h274M0-137v274" />
      </g>
      <ellipse rx="222" ry="49" transform="rotate(-25)" />
      <ellipse rx="193" ry="76" transform="rotate(37)" opacity=".55"/>
      <path d="M-125-56Q-30-152 105 0T-63 121" strokeDasharray="3 4"/>
      <g fill="currentColor"><circle cx="-125" cy="-56" r="4"/><circle cx="105" r="4"/>
        <circle cx="-63" cy="121" r="4"/><path d="M149-119l3 13 13 3-13 3-3 13-3-13-13-3 13-3z"/></g>
    </g>
  </svg>;
}

export function PublicPages() {
  return <>
    <section id="about-page" className="reading" aria-label="About Atlas" hidden>
      <div><h2>Why Atlas exists</h2><p>A store planner sees two stock figures for the same item. A shipping coordinator needs to know the recorded status of a shipment. Atlas brings those historical records into view while keeping each team’s work separate.</p></div>
      <div><h2>Meridian</h2><p>Inventory planners can search an assigned store by exact SKU and compare two observations when both are available. Each observation keeps its own source and snapshot time.</p><a href="/" data-page="#inventory">Explore inventory →</a></div>
      <div><h2>Northstar</h2><p>Operations coordinators can look up an exact shipment ID for Calgary DC03. Source administrators at both companies can review summaries of their own files.</p><a href="/" data-page="#shipments">Explore shipments →</a></div>
      <div><h2>About this project</h2><p>Atlas is a product management portfolio simulation. All companies and people are fictional. The application uses historical files and has no live connections to customer systems.</p><a href="/" data-page="#policy">Read the data policy →</a></div>
    </section>
    <section id="policy-page" className="reading" aria-label="Atlas access and data policy" hidden>
      <div><h2>Account access</h2><p>Use only your assigned account and keep its password private. Each account belongs to one company and role. Sign out before switching accounts or leaving a shared device.</p></div>
      <div><h2>Historical records</h2><p>The demo uses eight original simulation files. Missing information stays unknown. Stock snapshots and recorded shipment statuses cannot establish current availability, receipt or delivery. Atlas cannot change source records or initiate transfers.</p></div>
      <div><h2>Permitted searches</h2><p>Enter only a demo SKU or shipment ID. Keep real customer information out of searches. Meridian planners can search their assigned store. Northstar coordinators can search Calgary DC03 only. Administrators see source summaries for their own company.</p></div>
      <div><h2>Sessions and cookies</h2><p>Atlas uses a secure session cookie to keep you signed in. Sessions expire after 15 minutes of inactivity or eight hours in total. Sign out to end your session immediately.</p></div>
      <div><h2>Audit history</h2><p>Atlas records access events with a pseudonymous account identifier, action, time and outcome. The demo database resets on restart. This clears its audit history and active sessions. Hosting platform logs are separate.</p><a href="/" data-page="#about">About Atlas →</a></div>
    </section>
  </>;
}

export const theme = `
  :root { --ink:#102f2d; --paper:#f8f6ef; --rule:#d8d4c7; --brass:#936620;
    --gold:#e4c990; --display:Georgia,"Times New Roman",serif }
  body { background:var(--paper); color:var(--ink); font-family:"Helvetica Neue",Arial,sans-serif }
  main { width:min(92%,75rem); margin-bottom:0 }
  header { gap:1.75rem; border:0; padding:1.25rem 0 }
  header nav { margin-left:auto; padding:0; gap:2rem }
  header a { color:var(--ink); font-size:.94rem; font-weight:500; text-underline-offset:.45rem }
  header nav a[aria-current] { text-decoration:underline; text-decoration-color:var(--brass) }
  header .brand { display:flex; text-decoration:none; text-transform:uppercase;
    letter-spacing:.19em; font:normal 1.65rem var(--display); gap:.8rem; padding:0 }
  .brand svg { color:var(--brass) }
  #login-link,button { background:var(--ink); color:#fffaf0; border:1px solid var(--ink);
    border-radius:2px; padding:.75rem 1.5rem; gap:1rem; font-weight:500 }
  #login-link:hover,button:hover { background:#23544c; text-decoration:none }
  #logout,#return { color:var(--ink) }
  .hero { position:relative; isolation:isolate; overflow:hidden; padding:clamp(2rem,4vw,4rem) 6%;
    background:radial-gradient(ellipse at 82% 55%,#234941,transparent 58%),linear-gradient(115deg,#082320,#103733);
    color:var(--paper); border-bottom:3px solid #b5975d }
  .hero::after { content:""; position:absolute; inset:0; z-index:-1;
    background:repeating-linear-gradient(115deg,#ffffff03 0 1px,transparent 1px 5px) }
  .hero .tag,.tag { color:var(--gold); letter-spacing:.2em; font-size:.72rem; font-weight:500; margin:0 0 1rem }
  .hero .tag::before { content:""; display:inline-block; width:2.4rem; height:1px;
    background:currentColor; vertical-align:middle; margin-right:1rem }
  h1,h2,#directory strong { font-family:var(--display); font-weight:400; letter-spacing:-.035em }
  h1 { font-size:clamp(2.4rem,5vw,4rem); max-width:76%; line-height:1.04; overflow-wrap:anywhere }
  #title:focus-visible { outline:2px solid transparent; box-shadow:-3px 0 var(--gold); padding-left:.3em }
  .hero p { color:#e0e6dd; font-weight:400; max-width:min(65%,32rem); margin:1.25rem 0 0 }
  .globe { position:absolute; right:1%; width:32%; top:50%; transform:translateY(-50%);
    color:var(--gold); opacity:.5; z-index:-1 }
  main[data-view="home"] .hero { padding-block:clamp(3rem,5vw,5rem) }
  main[data-view="home"] h1 { max-width:53%; font-size:clamp(3rem,6.6vw,5.75rem); letter-spacing:-.045em }
  main[data-view="home"] .globe { width:46%; opacity:.96 }
  main[data-view="home"] #context { max-width:47%; font-size:1.06rem }
  #directory { gap:1px; background:var(--rule); border:1px solid var(--rule); margin:2rem 0;
    padding:0; grid-template-columns:repeat(3,minmax(0,1fr)); align-items:stretch }
  #directory a,#directory a:first-child { padding:clamp(1.3rem,2.4vw,2.1rem); color:var(--brass);
    border:0; border-radius:0; background:#fffef9; box-shadow:none; gap:.45rem }
  #directory a:hover { background:#f0eadc; box-shadow:inset 0 -3px var(--brass) }
  #directory svg { stroke-width:1.4; width:29px; height:29px; margin-bottom:.75rem }
  #directory a span { font-size:1.25rem; line-height:1 }
  #directory a strong,#directory a:first-child strong { font-size:clamp(1.35rem,2.1vw,1.8rem);
    line-height:1.2; color:var(--ink); overflow-wrap:anywhere }
  #directory a small,#directory a:first-child small,p,dt,footer { color:#475854 }
  .reading { max-width:60rem; margin:1rem auto 3rem; counter-reset:section }
  .reading div { display:grid; grid-template-columns:3rem 1fr 1.7fr; align-items:start;
    gap:.7rem 1rem; border-bottom:1px solid var(--rule); padding:2.25rem 0 }
  .reading div::before { counter-increment:section; content:counter(section,decimal-leading-zero);
    color:var(--brass); font:italic 1.3rem var(--display) }
  h2 { font-size:1.65rem; line-height:1.2 }
  .reading p,.reading h2 { margin:0 }
  .reading p { line-height:1.8 }
  .reading a,footer a { color:var(--ink); text-underline-offset:.3rem }
  .reading a { grid-column:3; font-weight:600 }
  form,article,#source-health article,#results.compare article,#results.compare article:first-child {
    border:1px solid var(--rule); border-top:2px solid #b19661; background:#fffef9; box-shadow:none; border-radius:2px }
  form { padding:clamp(1.25rem,4vw,3rem); max-width:54rem; margin:2rem auto }
  #access { max-width:38rem }
  label,dt { font-size:.88rem; font-weight:500 }
  input,select { border:1px solid #8a938c; background:#fff; border-radius:2px; min-height:3.25rem }
  #coverage,#review-limits { border-radius:0; background:#ece9de }
  #source-health .tag,#source-health [data-field="rows"],#results article h2 + dl > div:nth-child(3) dd { color:var(--brass) }
  #source-health [data-field="rows"] { font:normal 2.8rem var(--display) }
  #status { color:var(--ink); text-align:center }
  #status:empty { margin:0 }
  footer { margin-top:3rem; border-color:var(--rule); padding:1.7rem 0; gap:1rem }
  footer a:first-of-type { margin-left:auto }
  @media(max-width:54rem) {
    #directory { grid-template-columns:repeat(2,minmax(0,1fr)) }
    header,header nav { gap:1rem }
    header .brand { font-size:1.3rem }
    .reading div { grid-template-columns:2rem 1fr }
    .reading p,.reading a { grid-column:2 }
  }
  @media(max-width:42rem) {
    header { gap:.6rem; padding:1rem 0 .45rem }
    header nav { order:4; width:100%; justify-content:center; gap:1.75rem }
    #login-link,#logout { margin-left:auto; padding:.6rem 1rem }
    .hero .tag { font-size:.67rem; letter-spacing:.14em }
    .hero h1,main[data-view="home"] h1,.hero #context,main[data-view="home"] #context { max-width:100% }
    main[data-view="home"] h1 { font-size:clamp(2rem,10vw,3.8rem) }
    .hero .globe,main[data-view="home"] .globe { width:85%; right:-29%; opacity:.16 }
    #directory { grid-template-columns:1fr; margin-top:1rem }
    #directory a { grid-template-columns:auto 1fr auto; column-gap:1rem }
    #directory svg { grid-row:1/3; margin:0 }
    #directory span { grid-column:3; grid-row:1 }
    #directory strong,#directory small { grid-column:2 }
    #directory strong { grid-row:1 }
    .reading div { padding:1.5rem 0; gap:.75rem .4rem }
    footer span { width:100% }
    footer a:first-of-type { margin-left:0 }
  }
`;
