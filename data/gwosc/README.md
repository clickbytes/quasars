# GWOSC event list (gravitational-wave black holes)

- URL: https://gwosc.org/eventapi/json/allevents/ ; script: `scripts/fetch_gwosc.py data/gwosc`
- Retrieved: 2026-12-07. Raw JSON (git-ignored) SHA256 731f167b5545db5b3b4345994fde52730e260bb1112a739051be7f884fca7969
- Licence: GWOSC data are open (CC BY 4.0 as stated by the LIGO-Virgo-KAGRA collaborations; read level memory, confirm before redistribution). Cite GWTC papers for use.
- Content: 671 event entries (several catalogues, several versions); the script keeps the newest version per event name and writes one row per component (m1, m2) and per remnant where given: 877 stellar-black-hole rows after cleaning. Masses are source-frame, with 90% credible bounds as given.
- Caveats: marginal candidates are included in the list; a component below 3 Msun may be a neutron star (flagged). Component masses of one event are correlated posteriors, not independent measurements.
