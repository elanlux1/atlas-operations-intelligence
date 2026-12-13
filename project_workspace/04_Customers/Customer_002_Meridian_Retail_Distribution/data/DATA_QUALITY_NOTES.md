# Meridian discovery investigation (synthetic simulation)

## Reported baseline
90-day stakeholder estimates: 84,000 shipments, 8,400 exceptions, 3,600 manual investigations (1,260 proactive and 2,340 reactive). Reported associated shortages: 189 proactive and 936 reactive (15% and 40%). Association is not causation. Reported reactive financial impact CAD 280,000 (186,000 lost sales, 48,000 emergency transport, 32,000 promotional disruption, 14,000 penalties); overlap and attribution unverified.

## Source completeness warning
The file retrieval interface exposed only 462 data lines for the reactive CSV during upload, not the expected 936. The committed reactive file is incomplete and must not be used for full-population analysis until the original CSV is restored and verified. Proactive upload contained 189 data lines. CSVs were transferred as parsed text, not byte-identical originals. Earlier profiling results below are reported, not revalidated against complete sources in this commit.

## Reported profiling
1,125 cases, 33 columns per dataset (excluding any exported index), zero duplicate case/shipment IDs and zero timestamp violations under previous checks. Empty duplicate and timestamp registers preserved. Missing first signals 135 (22 proactive, 113 reactive); physical inventory 305, alternative stock 151, alternative delivery estimate 206, action 216, approval and replacement arrival 472 each, restoration 10, evidence notes 226. Proactive financial amounts not supplied. Missing values may be legitimate; do not impute.

## Signal investigation
18 tracking-update cases (6 proactive, 12 reactive) have generated supplemental synthetic carrier, TMS, WMS, POS/inventory and communication histories. Compare generated, received, visible and detected timestamps. Register contains 6 transmission-dominant, 3 visibility-dominant, 3 review-dominant, 3 non-actionable and 3 unknown receipt cases. These are designed scenarios, not independent historical evidence. Timing screen: 1 potential opportunity, 1 time available at detection, 3 insufficient time, 3 no alternative stock at snapshot, 10 unknown. Two-hour handling allowance unvalidated. Case MRD-SYN-00688: visible Oct 9 01:31:50, detected Oct 10 05:57, stockout Oct 10 08:00; 30.47 versus 2.05 hours available; 50 alternative units at snapshot, estimated delivery 8h plus assumed handling 2h. Earlier stock availability and sufficient quantity unconfirmed. No confirmed savings.

## Next steps
Restore full reactive source and validate all counts and links. Review MRD-SYN-00688 stock availability, demand, transport and costs. Investigate remaining 117 missing signals. Obtain non-shortage disruption records before estimating rates. Validate dynamic response deadlines, financial attribution and feasibility before approving any feature. Potential capabilities: integration/visibility, automated alerts, shortage prediction and prevention recommendations; not approved MVP requirements.
