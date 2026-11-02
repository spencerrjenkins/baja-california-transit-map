# Independent integration review

Reviewed November2,2026. Read-only review of the assembled snapshot containing555route inventory records,895patterns and2,447stop/reference records. This is a source/canonical/KML review, not an independent GoogleEarth or operating-service observation.

## Corrections recommended

1. **INEGI Ensenada cabecera metadata is wrong upstream.** Both official municipality registry responses (`/v2/mgem/02001` and `/v2/mgem/02`) return `nomgeo=Ensenada`, `cve_cab=0001`, but `nom_cab=Asientos`. Joining the municipality/cabecera codes gives locality020010001; its [official locality registry](https://gaia.inegi.org.mx/wscatgeo/v2/localidades/020010001) names **Ensenada**. Correct the displayed cabecera name toEnsenada and preserve `nom_cab_source_original=Asientos`, the correction source URL and an upstream-conflict note. Do not alter the boundary geometry or use the locality reference centroid as a transport terminal. Original responses are cached under `cache/review_inegi_*.json`.
2. **Separate reference vintages.** The boundary geometry is labeledDecember2025; the municipality registry explicitly attributes population fields toCensus2020. Add a separate population vintage/source and avoid implying these are2025or2026population estimates. Compatibility of historical population totals with the newer SanFelipe boundary is not established by the registry response alone.
3. **Research revisions need unique IDs.** Six Ensenada route IDs intentionally receive two sequential enrichment patches. They are not duplicate route families. The reviewed assembler emitted the same revision ID twice for each; use a patch ordinal or content identifier in revision IDs. Preserve both sequential provenance records.
4. **Historical pattern presentation needs a visible label/style.** All ten historical patterns whose parent route is currently reported have explicit KMLvisibility0, including the six2018Ensenada variants. This default is correct. However, these six inherit the normal blue bus style and their generated names omit2018because the generator uses `direction + route.name` instead of`pattern.name`. When manually enabled, prefixHISTORICAL2018/UNCERTAIN as appropriate and select the uncertainty style whenever the pattern itself is uncertain. This matters for the user's all-layers-enabled GoogleEarth view.
5. **Release dates are stale in the reviewed snapshot.** Canonical metadata still saysNov1research.1and the KMLDocument/READFIRST hardcodeNov1, despiteNov2research. Update cutoff/version consistently and distinguish actual dated query coverage from any newly chosen audit window. Do not imply that unqueried future dates were checked.

## Checks passed

- Every pattern references an existing route; every pattern-stop association references an existing pattern and stop.
- No located stop with declared BajaCalifornia municipality metadata is assigned to a different current INEGI statistical municipality, using a small rounding/boundary buffer. This is not a legal-boundary determination.
- The actual generated KML contains all895canonical patterns. Every historical pattern tested has explicit visibility0, including those within otherwise visible route families.
- Ordinary stop styling now uses labelscale0, iconscale0.28and a normal/highlightStyleMap. This directly addresses the previous dense label clutter; actual GoogleEarth readability remains the parent's viewer test.
- The southern checkpoint's5,106new reconstructed vertices are exact OSM source vertices. Its12recovered source catalog shapes preserve all4,983source coordinates.

## Stop-to-line alignment

The broader review checked1,680eligible located stop associations against source-vector patterns within the BajaCalifornia bounding region:1,602within30m and1,661within100m. There are19distances above100m requiring source-specific notes, not automatic snapping. Largest cases:

- COMUNDER702nocturno, TECNOLOGICO DE ENSENADA:378.45m.
- PasajeroCentro–Natura, BaseCentro:348.49m.
- Other flagged cases are at most166.3m, including source facility/rank points and approximate SITT stations.

The separate RuteaEnsenada audit remains772associations:770within30m,2within78m. Do not generalize that result to every Ensenada service: COMUNDER702has two broader-audit flags, including the378mcase. Preserve source points/paths and explain whether a point is a campus/facility reference or an exact boarding location; draw no unsupported connector and do not silently move a published coordinate.

Full machine-readable findings: `independent_review.json` and `independent_alignment_review.json`. The latter's denominator excludes unsupported/no-geometry, unlocated, schematic-air and out-of-region associations; it is not a claim that every source association in the entire inventory has been spatially verified.
