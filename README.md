# Baja California passenger transport mapping

The source-backed research dataset and layered map are being expanded following
review of the initial incomplete delivery. **The inventory is not exhaustive:** current operation, rural and
informal coverage, route-family reconciliation and many passenger fields remain
unresolved. The original research cutoff is November 1, 2026, with expanded research on November 2.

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
Raw source HTML, PDFs, images and browser data are excluded from the ZIP.
Attributed coordinate facts retain source-specific rights.
