V6.4.3 — incremental test build
Extract all files and open index.html. Keep V6.4.2 as backup. Separate save storage.
Data maintenance: edit data/*.csv or metadata.json, then run python build_data.py to regenerate data.js. Do not edit data.js directly. CSVs were exported from the newer embedded V6.4.2 data to preserve its baseline; older uploads were inspected by header but not merged. Schema validation is limited to headers and types. No browser gameplay verification completed.
Changes: separated data, JS and CSS; restored visibility of setup buttons; required Protector/Conqueror selection; restricted Scouts to deployed units in setup; added formation casualty panels. Transport management, sticky objective overhaul, Cawl undo investigation, enhancements and full wargear remain pending.
