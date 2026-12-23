const messages = {
  closed: "Preview only. Data access is disabled pending review.",
  loading: "Searching historical records…",
  empty: "No accessible matches.",
  unavailable: "Search unavailable. Try again later.",
};

export function SearchPreview({ state }: { state: keyof typeof messages }) {
  return <main>
    <header>ATLAS / OPERATIONS INTELLIGENCE</header>
    <h1>Search historical records</h1>
    <p role="status">{messages[state]}</p>
    <fieldset disabled>
      <legend>Find an exact match</legend>
      <label>Identifier type
        <select defaultValue="SKU">
          {["Shipment", "Exception", "Ticket", "SKU", "Store", "Warehouse"].map(
            type => <option key={type}>{type}</option>
          )}
        </select>
      </label>
      <label>SKU ID <input required maxLength={128} /></label>
      <label>Store ID <input required maxLength={128} /></label>
      <button type="button">Search</button>
    </fieldset>
    <p>Historical system stock does not establish current availability.</p>
  <footer><small>Local preview · Fictional portfolio simulation</small></footer>
  </main>;
}
