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

export function Compass() {
  const ticks = Array.from({length: 120}, (_, i) => i * 3).map(angle =>
    <path key={angle} transform={`rotate(${angle})`} d={angle % 15 ? "M0-152v4" : "M0-152v10"} />);
  return <svg className="compass" viewBox="-250 -182 500 364" aria-hidden="true" fill="none" stroke="currentColor">
    <defs>
      <linearGradient id="metal" x2="90%" y2="100%">
        <stop stopColor="#967046"/><stop offset=".35" stopColor="#fff1bc"/>
        <stop offset=".6" stopColor="#c09860"/><stop offset="1" stopColor="#fff1c8"/>
      </linearGradient>
      <radialGradient id="dial" cx=".35" cy=".2" r=".8">
        <stop stopColor="#28445c"/><stop offset="1" stopColor="#071320"/>
      </radialGradient>
    </defs>
    <g strokeWidth=".6" opacity=".45">
      <path d="M-250 0h500M0-182v364M-180-180l360 360M-180 180l360-360"/>
      <circle r="176" strokeDasharray="1 5"/><circle r="165"/>
      <ellipse rx="244" ry="105" transform="rotate(-24)"/>
    </g>
    <circle r="158" fill="url(#dial)" stroke="url(#metal)" strokeWidth="3"/>
    <g strokeWidth=".8">{ticks}<circle r="140"/><circle r="110" strokeDasharray="2 4"/></g>
    <g transform="rotate(18)">
      {[0,45,90,135,180,225,270,315].map(angle =>
        <g key={angle} transform={`rotate(${angle})`}>
          <path d="M0-108V-30" opacity=".38"/>
          <path d="M0-95L15-36 0 0-15-36Z" fill="#152839" strokeWidth=".7"/>
          <path d="M0-95L15-36 0 0Z" fill="url(#metal)" stroke="none"/>
        </g>)}
      {[0,90,180,270].map(angle =>
        <g key={angle} transform={`rotate(${angle})`}>
          <path d="M0-136L23-23 0 0-23-23Z" fill="#0c1c2a"/>
          <path d="M0-136L23-23 0 0Z" fill="url(#metal)" stroke="none"/>
        </g>)}
    </g>
    <circle r="12" fill="#0d1b29"/><circle r="6" fill="url(#metal)"/>
    <path d="M-219 0h18m-9-9V9M201 0h18m-9-9V9"/>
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
  :root { --ink:#101f30; --paper:#f7f5ef; --rule:#dbd5c7; --brass:#805d2e;
    --gold:#e7c894; --display:"Iowan Old Style","Palatino Linotype",Georgia,serif }
  body { background:var(--paper); color:var(--ink); font-family:"Helvetica Neue",Arial,sans-serif }
  main { width:min(91%,78rem); margin-bottom:0 }
  header { gap:2.5rem; border:0; padding:1.35rem 0 }
  header nav { margin-left:auto; padding:0; gap:2.2rem }
  header a { color:var(--ink); font-size:.94rem; font-weight:500; text-underline-offset:.55rem }
  header nav a[aria-current] { text-decoration:underline; text-decoration-color:var(--brass) }
  header .brand { text-transform:uppercase; letter-spacing:.22em; font:normal 1.65rem var(--display);
    gap:.8rem; padding:0; text-decoration:none }
  .brand svg { color:var(--brass) }
  #login-link,button { background:var(--ink); color:#fffbef; border:1px solid var(--ink);
    border-radius:4px; padding:.75rem 1.5rem; gap:1.5rem; font-weight:500 }
  #login-link span { color:var(--gold) }
  #login-link:hover,button:enabled:hover { background:#294159; text-decoration:none }
  #logout,#return { color:var(--ink) }
  #logout:hover,#return:hover { color:white }
  :is(a,button,input,select):focus-visible { outline:3px solid var(--brass); outline-offset:4px }
  .hero { position:relative; isolation:isolate; overflow:hidden; padding:clamp(2rem,4vw,4rem) 6%;
    background:radial-gradient(ellipse at 78% 45%,#263e53,transparent 58%),linear-gradient(115deg,#081420,#102337);
    color:var(--paper); border-radius:6px; box-shadow:0 12px 30px #17263812 }
  .hero::after { content:""; position:absolute; inset:9px; border:1px solid #e7c89455; pointer-events:none }
  .hero .tag { color:var(--gold); letter-spacing:.22em; font-size:.72rem; font-weight:500; margin:0 0 1.25rem }
  .hero .tag::before { content:""; display:inline-block; width:2.4rem; height:1px;
    background:currentColor; vertical-align:middle; margin-right:1rem }
  h1,h2,#directory strong { font-family:var(--display); font-weight:400; letter-spacing:-.035em }
  h1 { font-size:clamp(2.4rem,5vw,4rem); max-width:72%; line-height:1.04; overflow-wrap:anywhere }
  h1 em { display:block; color:var(--gold); font-weight:400 }
  #title:focus-visible { outline:2px solid var(--gold); outline-offset:4px }
  .hero p { color:#e1e6eb; font-weight:400; max-width:min(65%,32rem); margin:1.25rem 0 0 }
  .compass { position:absolute; right:1%; width:29%; height:90%; top:5%; color:var(--gold); z-index:-1 }
  main[data-view="home"] .hero { padding-block:clamp(3rem,5vw,4.4rem) }
  main[data-view="home"] h1 { font-size:clamp(3rem,6.45vw,5.75rem); line-height:.97 }
  main[data-view="home"] .compass { width:46%; right:3% }
  main[data-view="home"] #context { max-width:min(47%,26rem); font-size:1.04rem }
  #directory { gap:1rem; margin:2.25rem 0; padding:0; grid-template-columns:repeat(3,minmax(0,1fr)); align-items:stretch }
  #directory h2 { grid-column:1/-1; display:flex; align-items:center; gap:1.3rem; margin:0 0 .45rem }
  #directory h2::after { content:""; flex:1; height:1px; background:var(--rule) }
  #directory a { padding:clamp(1.25rem,2.1vw,1.9rem); color:var(--brass); border:1px solid var(--rule);
    border-radius:5px; background:#fffefa; box-shadow:0 5px 16px #21233006; gap:.45rem }
  #directory a:hover { border-color:#af8c54; box-shadow:0 9px 24px #17263812 }
  #directory svg { stroke-width:1.45; width:28px; height:28px; margin-bottom:1rem }
  #directory a span { font-size:1.15rem; line-height:1.5; color:var(--brass) }
  #directory a strong { font-size:clamp(1.35rem,2vw,1.7rem); line-height:1.2; color:var(--ink); overflow-wrap:anywhere }
  #directory a small,p,dt,footer { color:#505d69 }
  @media(prefers-reduced-motion:no-preference) {
    #directory a { transition:transform .2s,box-shadow .2s,border-color .2s }
    #directory a:hover { transform:translateY(-3px) }
  }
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
    border:1px solid var(--rule); border-top:2px solid #b19661; background:#fffefa; box-shadow:0 8px 26px #1726380b; border-radius:5px }
  form { padding:clamp(1.25rem,4vw,3rem); max-width:54rem; margin:2rem auto }
  #access { max-width:38rem }
  #access h2,#results article h2 { border-bottom:1px solid var(--rule); padding-bottom:1rem }
  #access h2 { margin-bottom:1.6rem }
  #source-health .tag { letter-spacing:.14em }
  label,dt { font-size:.88rem; font-weight:500 }
  input,select { border:1px solid #8a938c; background:#fff; border-radius:2px; min-height:3.25rem }
  #coverage,#review-limits { border-radius:0; background:#eeeae0 }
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
    header nav { order:4; width:100%; justify-content:center; gap:1.3rem }
    .hero { padding:2.4rem 1.65rem }
    #login-link,#logout { margin-left:auto; padding:.6rem 1rem }
    .hero .tag { font-size:.67rem; letter-spacing:.14em }
    .hero h1,main[data-view="home"] h1,.hero #context,main[data-view="home"] #context { max-width:100% }
    main[data-view="home"] h1 { font-size:clamp(2rem,10vw,3.8rem) }
    .hero .compass,main[data-view="home"] .compass { width:80%; right:-32%; opacity:.14 }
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
