# Source-specific official feeder input rights

Checked during research with cutoff **2026-11-01**. These notes apply to individual sources, not a blanket license for the compilation.

| Producer | Evidence | Distribution decision |
| --- | --- | --- |
| MTS | Its [Developer License Agreement](https://www.sdmts.com/business-center/app-developers/terms-and-conditions) explicitly permits use, reproduction and redistribution of GTFS data under limited, revocable terms. Ownership is retained; agency trademarks/copyrighted material are excluded from this permission. | The factual selected-route input extract may be included with source attribution and a link to the agreement. No MTS logo is included. Preserve the agency's disclaimers and do not imply endorsement. |
| Imperial Valley Transit | Its [GTFS Data page and Transit Feed License Agreement](https://www.ivtransit.com/policies/gtfs-data) explicitly permit use, reproduction and redistribution of IVT data, subject to retained ownership, disclaimer and no-logo terms. | The factual selected-route input extract may be included with attribution and the agreement link. No IVT logo is included. Original source geometry warnings remain in the validator report. |
| YCAT / YCIPTA | The [current producer feed](https://rapid.nationalrtap.org/GTFSFileManagement/UserUploadFiles/11462/ycatfeed1.zip) identifies the agency and publication/version, but no license field or explicit source redistribution permission was established. Discovery catalogs identify provenance, not an independent license grant. | **Do not distribute `ycat_official_input_feed_extract.zip` in the delivery archive.** Keep it as a local research input. Supply the producer URL, recorded source checksum, validation report, retrieval instructions and attributed normalized factual records, with rights unresolved. No open-data license is claimed. |

The current producer archives are not reconstructed Mexican GTFS. Each source-specific extract was checked with MobilityData GTFS Validator8.0.1, using date2026-11-01. Validation does not grant redistribution rights.

OpenStreetMap-derived coach-terminal point records form a separately identifiable subset: **© OpenStreetMap contributors, ODbL1.0**, [copyright and attribution](https://www.openstreetmap.org/copyright), [license](https://opendatacommons.org/licenses/odbl/1-0/). The source feature URL is retained on each of the two point records. US Census address-range geocoding is US federal geographic information; the coordinate is an interpolation and does not certify an actual bus slip.

All original operator page wording, photographs, frontend assets and other copyrighted raw files remain outside the delivery ZIP. `private_cache/` is an internal retrieval checkpoint and must not be copied into distribution. Source URLs and hashes allow future authorized re-retrieval without presenting the working cache as licensed content.
