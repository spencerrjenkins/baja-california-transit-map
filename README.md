# Baja California passenger transport mapping

The master prompt has been executed into a source-backed research dataset and
layered map. **The inventory is not exhaustive:** current operation, rural and
informal coverage, route-family reconciliation and many passenger fields remain
unresolved. The research cutoff is November 1, 2026.

- [Download the delivery ZIP](output/Baja_California_Transporte_Publico.zip)
- [Open the KMZ](output/Baja_California_Transporte_Publico.kmz)
- [Coverage, dates and usage](output/README.md)
- [Exact outstanding work](output/audits/OUTSTANDING_WORK.md)
- [Validation](output/validation.md)
- [Canonical structured data](data/canonical.json)

Use Python 3.11+ and the supplied dependency lock. The offline build reads the
canonical JSON and retained reference geography:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/validate_delivery.py
```

`scripts/assemble.py` reconciles the durable research bundles. The release
contains KML/KMZ, GeoPackage, GeoJSON, normalized CSVs, evidence and gap registers,
coverage and passenger audits, previews, scripts and source-specific rights.
Raw source caches and proprietary bulk geometry are excluded from the ZIP.
