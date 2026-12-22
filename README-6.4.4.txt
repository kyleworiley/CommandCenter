V6.4.4 — architecture preview (not a finished gameplay release)
Extract the entire ZIP and open index.html in Chrome. Keep the original V6.4.3 separately.
Adeptus Mechanicus: existing engine, separate muster and battlefield views, formation model controls added to datasheet. Storage keys changed; use export/import to transfer older saves (not tested).
T’au Empire: source-derived draft roster, points, detachment catalog and source card text. No battlefield support yet. No images supplied. Draft roster export is not a battle save.
Faction CSVs are under factions/. extract_factions.py regenerates the catalog from the original saved HTML files (requires BeautifulSoup). The older AdMech battle engine still uses its own CSVs and faction-specific code; the new catalog does not replace that engine's data yet.
Not implemented: generic battle rules engine, full enhancements, transports, all wargear, shared Battle-shock, Scout and sticky objective corrections, complete regression tests. No browser gameplay test performed. JavaScript syntax checks passed.
