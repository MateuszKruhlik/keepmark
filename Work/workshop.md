# 3D workshop decisions

**Artifact** · Workshop printing setup and external CAD folder `cad/workshop-parts/` (kept outside this starter).

**Under review** · Adding an external carbon-and-HEPA filter box before considering any future high-temperature filament tests.

**Evidence** · Air monitor spiked during an indoor ABS test print (2026-06-18). Six caliper-measured test pieces confirmed 0.20 mm per-side clearance balances slide fit against rattle (2026-10-19). Audit of the last 20 prints showed 18 were functional brackets and covers, and 2 needed resin detail (2026-11-14). A test bracket in high-flow PETG sagged after two hours at 60 °C (2026-12-07). Nozzle wear was last checked on 2026-08-12 (stale after ~400 print hours).

**Proposal** · Build an external carbon-and-HEPA filter box for future enclosure tests. Open until approved.

**Decision** · 2026-12-07 (D-06): Rejected: high-flow PETG for load-bearing brackets; keep standard PETG. A test bracket sagged after two hours at 60 °C.

**Next** · Re-inspect the 0.4 mm nozzle for wear (August check is stale), and decide whether to build the filter box.

## Decision log

| ID | Date | Decision | Status | Reason or reopen trigger |
| --- | --- | --- | --- | --- |
| D-01 | 2026-04-20 | Press-fit clearance: 0.15 mm per side. | Superseded by D-04 | Starting value from the CAD template. |
| D-02 | 2026-06-18 | Boundary: no ABS or ASA printing indoors without an exterior exhaust. | Active | An air monitor spiked during a test print. |
| D-03 | 2026-09-28 | Boundary: never design a part that opens or touches mains wiring. | Active | Electrical safety. |
| D-04 | 2026-10-19 | Press-fit clearance: 0.20 mm per side. | Active | 0.15 mm bound on textured parts; 0.20 mm fit all six measured test pieces. |
| D-05 | 2026-11-15 | NO-BUY: resin printer (about $1,200 with wash, cure and exhaust). | Active | 18 of the last 20 prints were functional parts. Reopen in Q1 2027, after a move to a ventilated room, or if resin-only parts pass 30%. |
| D-06 | 2026-12-07 | Rejected: high-flow PETG for load-bearing brackets. Keep standard PETG. | Active | A test bracket sagged after two hours at 60 °C. |
