#!/usr/bin/env python3
"""Independent delivery checks, using canonical data rather than build internals.

Usage: .venv/bin/python scripts/validate_delivery.py
       .venv/bin/python scripts/validate_delivery.py --canonical-only

Downloads the unmodified official OGC KML 2.2 schema and its Atom/xAL imports
once, then validates a local copy with imports resolved locally. A schema fetch
failure is reported honestly and fails the full delivery check. No viewer test
is inferred from programmatic parsing or GDAL import.
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import math
import re
import sqlite3
import subprocess
import sys
import time
import unicodedata
import zipfile
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

# Source-preserving long route coordinates and factual JSON arrays legitimately
# exceed the csv module's 128 KiB default. Keep a finite 64 MiB field ceiling.
csv.field_size_limit(64 * 1024 * 1024)

from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
NS = {"k": "http://www.opengis.net/kml/2.2"}
GEOMETRY_CLASSES = {"source_vector", "digitized", "text_reconstructed", "approximate_corridor", "schematic_connection", "unknown"}
SCHEMAS = {
    "ogckml22.xsd": "https://schemas.opengis.net/kml/2.2.0/ogckml22.xsd",
    "atom-author-link.xsd": "https://schemas.opengis.net/kml/2.2.0/atom-author-link.xsd",
    "xAL.xsd": "https://docs.oasis-open.org/election/external/xAL.xsd",
}
CLOCK_FIELDS = {"departure_time", "arrival_time", "first_departure", "last_departure", "start_time", "end_time"}
DATE_FIELDS = {"start_date", "end_date", "date", "service_date", "departure_date", "arrival_date", "effective_date", "valid_from", "valid_until", "retrieved_at", "publication_date", "verification_date"}
TABLE_ALIASES = {"route": "routes", "pattern": "route_patterns", "route_pattern": "route_patterns", "stop": "stops", "operator": "operators", "source": "sources", "fare": "fares", "crossing": "crossings", "schedule": "departures_or_frequency_bands", "travel_time": "travel_time_estimates"}


class Audit:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.checks = []

    def error(self, code, message, **context):
        self.errors.append(dict(code=code, message=message, **context))

    def warn(self, code, message, **context):
        self.warnings.append(dict(code=code, message=message, **context))

    def check(self, name, result, **details):
        self.checks.append(dict(name=name, result=result, **details))


def rows(data, name):
    return data.get(name, [])


def aslist(value):
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def finite(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def coordinate_pairs(geometry):
    if not geometry:
        return
    if geometry.get("type") == "GeometryCollection":
        for child in geometry.get("geometries", []):
            yield from coordinate_pairs(child)
        return
    def descend(value):
        if isinstance(value, (list, tuple)) and len(value) >= 2 and all(isinstance(v, (int, float)) for v in value[:2]):
            yield value
        elif isinstance(value, (list, tuple)):
            for child in value:
                yield from descend(child)
    yield from descend(geometry.get("coordinates", []))


def check_coordinate(audit, coordinate, record_id, location):
    if len(coordinate) < 2 or not all(finite(v) for v in coordinate):
        audit.error("nonfinite_coordinate", "Coordinate contains a missing/non-finite numeric value.", id=record_id, location=location)
        return
    lon, lat = coordinate[:2]
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        audit.error("coordinate_range", "Coordinate is outside WGS84 longitude/latitude bounds; check CRS/order.", id=record_id, coordinate=coordinate, location=location)


def clock_seconds(value):
    if value is None or value == "":
        return None
    match = re.fullmatch(r"(\d+):(\d{2})(?::(\d{2}))?", str(value))
    if not match or int(match[2]) > 59 or int(match[3] or 0) > 59:
        raise ValueError(str(value))
    return int(match[1])*3600 + int(match[2])*60 + int(match[3] or 0)


def currency_uncertainty_stated(record):
    """Require an explicit currency qualification, not unrelated uncertainty."""
    text = " ".join(str(record.get(k) or "") for k in [
        "notes", "currency_notes", "currency_uncertainty_reason",
    ]).lower()
    return any(re.search(pattern, text) for pattern in [
        r"\b(?:iso(?:\s*4217)?\s+)?currency(?:\s+code)?\s+(?:(?:is|was|remains?)\s+)?(?:unknown|unconfirmed|uncertain|unspecified|null|not\s+(?:stated|specified|printed|identified|established|verified))\b",
        r"\bno\s+printed\s+(?:iso(?:\s*4217)?\s+)?currency(?:\s+code)?\b",
        r"\bno\s+(?:iso(?:\s*4217)?\s+)?currency(?:\s+code)?\s+(?:is\s+)?(?:printed|stated|specified|identified|provided)\b",
        r"\bmoneda\s+(?:(?:es|esta|está)\s+)?(?:desconocida|sin\s+confirmar|no\s+(?:indicada|especificada|confirmada))\b",
    ])


def qualified_symbol_only_currency(row, sources):
    """An original numeric price may survive without an invented ISO code.

    Null is intentional only when the fare retains the printed symbol/amount,
    explicitly explains its currency uncertainty, and cites a traceable source
    that also documents the limitation. A symbol alone never selects an ISO
    currency or excuses an unsupported non-null code.
    """
    if "currency" not in row or row["currency"] is not None:
        return False
    symbol = row.get("currency_symbol_original")
    original = row.get("amount_original")
    if (not isinstance(symbol, str) or not symbol.strip()
            or symbol != symbol.strip() or len(symbol) > 16
            or any(c.isdigit() or c.isspace() for c in symbol)
            or not any(unicodedata.category(c) == "Sc" for c in symbol)
            or not isinstance(original, str) or symbol not in original
            or not re.search(r"\d", original)
            or not currency_uncertainty_stated(row)):
        return False
    for source_id in aslist(row.get("source_ids")):
        source = sources.get(source_id, {})
        if not currency_uncertainty_stated(source):
            continue
        try:
            url = urlsplit(source.get("url") or "")
            date.fromisoformat(str(source.get("retrieved_at") or "")[:10])
        except (ValueError, TypeError):
            continue
        if url.scheme in {"http", "https"} and url.netloc:
            return True
    return False


def canonical_checks(data, audit):
    indexes = {}
    tables = {k: v for k, v in data.items() if isinstance(v, list)}
    for table, records in tables.items():
        ids = [r.get("id") for r in records]
        missing = sum(i is None or i == "" for i in ids)
        if missing:
            audit.error("missing_id", "Canonical records lack stable IDs.", table=table, count=missing)
        duplicates = [k for k, n in Counter(ids).items() if n > 1]
        if duplicates:
            audit.error("duplicate_id", "Duplicate canonical IDs.", table=table, ids=duplicates[:30], count=len(duplicates))
        indexes[table] = {r.get("id"): r for r in records}
    refs = {
        "routes": {"operator_id": "operators", "operating_operator_id": "operators", "authority_operator_id": "operators"},
        "route_patterns": {"route_id": "routes", "calendar_id": "service_calendars"},
        "pattern_stops": {"pattern_id": "route_patterns", "stop_id": "stops"},
        "stop_times": {"pattern_id": "route_patterns", "stop_id": "stops", "calendar_id": "service_calendars"},
        "calendar_exceptions": {"calendar_id": "service_calendars"},
        "departures_or_frequency_bands": {"route_id": "routes", "pattern_id": "route_patterns", "calendar_id": "service_calendars", "origin_stop_id": "stops", "destination_stop_id": "stops", "at_stop_id": "stops", "query_id": "booking_queries"},
        "fares": {"route_id": "routes", "pattern_id": "route_patterns", "operator_id": "operators", "query_id": "booking_queries"},
        "travel_time_estimates": {"route_id": "routes", "pattern_id": "route_patterns"},
        "transfers": {"route_id": "routes", "crossing_id": "crossings", "from_stop_id": "stops", "to_stop_id": "stops", "from_route_id": "routes", "to_route_id": "routes", "from_pattern_id": "route_patterns", "to_pattern_id": "route_patterns"},
        "published_stop_time_lists": {"route_id": "routes", "pattern_id": "route_patterns", "stop_id": "stops"},
        "border_wait_snapshots": {"crossing_id": "crossings"},
        "inventory_leads": {"route_id": "routes", "operator_id": "operators"},
        "booking_queries": {"operator_id": "operators"},
        "source_route_records": {"canonical_route_id": "routes"},
        "reconciliation": {"canonical_route_id": "routes"},
    }
    for table, records in tables.items():
        for row in records:
            rid = row.get("id")
            for field, target in refs.get(table, {}).items():
                value = row.get(field)
                if value not in [None, ""] and value not in indexes.get(target, {}):
                    audit.error("foreign_key", "Canonical reference does not resolve.", table=table, id=rid, field=field, value=value, target=target)
            for source_id in aslist(row.get("source_ids")):
                if source_id not in indexes.get("sources", {}):
                    audit.error("source_reference", "Evidence source ID does not resolve.", table=table, id=rid, source_id=source_id)
            if table in {"routes", "route_patterns", "stops", "departures_or_frequency_bands", "fares", "travel_time_estimates", "crossings"} and not row.get("source_ids"):
                audit.warn("record_without_source", "Record has no canonical source links.", table=table, id=rid)
            for field in DATE_FIELDS:
                value = row.get(field)
                if value in [None, ""]:
                    continue
                try:
                    if "T" in str(value) or " " in str(value):
                        datetime.fromisoformat(str(value).replace("Z", "+00:00"))
                    else:
                        date.fromisoformat(str(value))
                except (ValueError, TypeError):
                    audit.error("date_format", "Normalized date is not ISO8601; preserve original wording in a separate field.", table=table, id=rid, field=field, value=value)
            for field in CLOCK_FIELDS:
                value = row.get(field)
                if value in [None, ""]:
                    continue
                try:
                    clock_seconds(value)
                except ValueError:
                    audit.error("clock_format", "Normalized clock is invalid; extended GTFS hours are accepted.", table=table, id=rid, field=field, value=value)
            for field in ["timezone", "agency_timezone"]:
                if row.get(field):
                    try:
                        ZoneInfo(row[field])
                    except (ZoneInfoNotFoundError, ValueError, TypeError):
                        audit.error("timezone", "IANA timezone is invalid/unavailable.", table=table, id=rid, field=field, value=row[field])
            for field in ["amount", "duration_minutes", "min_minutes", "max_minutes", "headway_min_minutes", "headway_max_minutes", "route_length_km", "wait_minutes_typical"]:
                if row.get(field) is not None:
                    if not finite(row[field]) or row[field] < 0:
                        audit.error("numeric_range", "Quantity must be finite and non-negative; unknown must be null.", table=table, id=rid, field=field, value=row[field])
            for lower, upper in [("min_minutes", "max_minutes"), ("headway_min_minutes", "headway_max_minutes")]:
                if finite(row.get(lower)) and finite(row.get(upper)) and row[lower] > row[upper]:
                    audit.error("range_order", "Lower range bound exceeds upper bound.", table=table, id=rid, lower=lower, upper=upper)
    for row in rows(data, "field_evidence"):
        table = row.get("table") or row.get("entity_type")
        table = TABLE_ALIASES.get(table, table)
        entity = row.get("record_id") or row.get("entity_id")
        if table in indexes and entity not in indexes[table]:
            audit.error("field_evidence_reference", "Field evidence entity does not resolve.", id=row["id"], table=table, entity_id=entity)
    for row in rows(data, "stops"):
        a, b = row.get("lon"), row.get("lat")
        if (a is None) != (b is None):
            audit.error("partial_point", "A point must have both coordinates or neither.", id=row["id"])
        if a is not None and b is not None:
            check_coordinate(audit, [a, b], row["id"], "canonical stop")
    for row in rows(data, "route_patterns"):
        geometry, gc = row.get("geometry"), row.get("geometry_class")
        if gc not in GEOMETRY_CLASSES:
            audit.error("geometry_class", "Unsupported geometry confidence vocabulary.", id=row["id"], value=gc)
        if geometry and gc == "unknown":
            audit.error("unknown_geometry_class", "A mapped shape must state its actual geometry provenance.", id=row["id"])
        for coordinate in coordinate_pairs(geometry):
            check_coordinate(audit, coordinate, row["id"], "canonical pattern")
        for stop in aslist(row.get("stop_ids")):
            if stop not in indexes.get("stops", {}):
                audit.error("embedded_stop_reference", "Pattern's embedded stop ID does not resolve.", id=row["id"], stop_id=stop)
    symbol_only_fares = []
    for row in rows(data, "fares"):
        if row.get("amount") is not None:
            if row.get("currency") not in {"MXN", "USD", "CNY"}:
                if qualified_symbol_only_currency(row, indexes.get("sources", {})):
                    symbol_only_fares.append(row["id"])
                else:
                    audit.error("fare_currency", "Numeric fare needs a supported ISO currency, or explicit null with original symbol/amount and source-backed currency-uncertainty qualification.", id=row["id"], currency=row.get("currency"))
            if row["amount"] == 0:
                route = indexes.get("routes", {}).get(row.get("route_id"), {})
                text = (" ".join(str(row.get(k, "")) for k in ["evidence_type", "category", "notes", "eligibility", "fare_type"])
                        + " " + " ".join(str(route.get(k, "")) for k in ["name", "eligibility", "fare_note", "fare_summary"])).lower()
                explanatory = any(w in text for w in ["free", "eligible", "violeta", "gratis", "gratuit", "concession", "child", "disability", "published_fare"])
                if not row.get("source_ids") or not explanatory:
                    audit.error("unexplained_zero_fare", "Zero fare lacks explicit free/eligible evidence; unknown is not zero.", id=row["id"], route_id=route.get("id"))
    audit.check("fare_currency_provenance", "pass" if not any(e["code"] == "fare_currency" for e in audit.errors) else "fail", qualified_symbol_only_fares=len(symbol_only_fares), note="Explicit null ISO codes require a retained printed symbol and original amount, fare-level currency qualification, and a cited HTTP(S) source with retrieval date and its own qualification. No currency is inferred from '$', locale or numeric magnitude.")
    for row in rows(data, "service_calendars"):
        if row.get("start_date") and row.get("end_date") and row["start_date"] > row["end_date"]:
            audit.error("calendar_range", "Service calendar ends before it starts.", id=row["id"])
    for row in rows(data, "calendar_exceptions"):
        if str(row.get("exception_type")) not in {"1", "2"}:
            audit.error("calendar_exception_type", "Calendar exception must explicitly add(1) or remove(2) service.", id=row["id"], exception_type=row.get("exception_type"))
    timed = defaultdict(list)
    for row in rows(data, "stop_times"):
        if row.get("departure_time"):
            # Many dated journeys legitimately share a direction pattern.
            # Comparing timepoints from different runs invents regressions.
            timed[(row.get("pattern_id"), row.get("journey_id") or row.get("trip_id"))].append(row)
    cross_zone_order_skips=0
    for (pattern, journey), records in timed.items():
        ordered = sorted(records, key=lambda r: r.get("stop_sequence", r.get("sequence", 0)) or 0)
        for a, b in zip(ordered, ordered[1:]):
            try:
                if a.get("timezone") and b.get("timezone") and a["timezone"]!=b["timezone"]:
                    # Geographic zones do not prove a seller's display-clock
                    # convention. Cross-zone elapsed checks need explicit basis.
                    cross_zone_order_skips+=1
                    continue
                ad=a.get("departure_date") or a.get("service_date")
                bd=b.get("departure_date") or b.get("service_date")
                a_seconds=clock_seconds(a["departure_time"])
                b_seconds=clock_seconds(b["departure_time"])
                if ad and bd:
                    a_seconds+=date.fromisoformat(ad).toordinal()*86400
                    b_seconds+=date.fromisoformat(bd).toordinal()*86400
                regresses = b_seconds < a_seconds
            except ValueError:
                continue
            if regresses:
                p = indexes["route_patterns"].get(pattern, {})
                conflict = any(x in json.dumps(p, ensure_ascii=False).lower() for x in ["conflict", "quarantin", "suspect", "nonmonot", "invalid"])
                if conflict:
                    audit.warn("acknowledged_time_regression", "Source timepoint regression is explicitly flagged; retained as uncertain evidence.", pattern_id=pattern, from_id=a["id"], to_id=b["id"])
                else:
                    audit.error("unflagged_time_regression", "Timepoint goes backwards within the same source journey without a conflict flag or explicit date/extended-hour correction.", pattern_id=pattern, journey_id=journey, from_id=a["id"], to_id=b["id"])
    audit.check("journey_timepoint_order", "pass" if not any(e["code"]=="unflagged_time_regression" for e in audit.errors) else "fail", journey_groups=len(timed), cross_zone_comparisons_not_assumed=cross_zone_order_skips, method="Group by pattern and journey/trip ID; use explicit dates when present; no assumed overnight rollover or seller clock-zone conversion.")
    dated_elapsed_checked = 0
    elapsed_skips = Counter()
    for row in rows(data, "departures_or_frequency_bands"):
        if row.get("duration_minutes") is None or not row.get("service_date"):
            continue
        origin = indexes.get("stops", {}).get(row.get("origin_stop_id"), {})
        destination = indexes.get("stops", {}).get(row.get("destination_stop_id"), {})
        source_zone = row.get("timezone")
        if not source_zone or source_zone != origin.get("timezone") or source_zone != destination.get("timezone"):
            elapsed_skips["source_clock_basis_or_endpoint_timezone_unconfirmed"] += 1
            continue
        if row.get("evidence_type") != "published_timetable":
            elapsed_skips["non_exact_evidence_type"] += 1
            continue
        try:
            start_seconds = clock_seconds(row.get("departure_time"))
            end_seconds = clock_seconds(row.get("arrival_time"))
            if start_seconds is None or end_seconds is None:
                elapsed_skips["missing_endpoint_clock"] += 1
                continue
            day = date.fromisoformat(row["service_date"])
            zone = ZoneInfo(source_zone)
            midnight = datetime(day.year, day.month, day.day, tzinfo=zone)
            departure = midnight + timedelta(seconds=start_seconds)
            arrival = midnight + timedelta(seconds=end_seconds, days=int(row.get("arrival_day_offset") or 0))
            if any(t.replace(fold=0).utcoffset() != t.replace(fold=1).utcoffset() for t in [departure, arrival]):
                elapsed_skips["ambiguous_DST_fold_requires_explicit_interpretation"] += 1
                continue
            elapsed = (arrival.astimezone(timezone.utc)-departure.astimezone(timezone.utc)).total_seconds()/60
            if elapsed < 0:
                audit.error("dated_negative_elapsed", "Date-specific endpoint clocks imply negative elapsed time; no next-day rollover is invented.", id=row["id"], timezone=source_zone, service_date=row["service_date"])
            elif abs(elapsed-row["duration_minutes"]) > 1:
                audit.error("dated_elapsed_mismatch", "Recorded duration disagrees with date-specific UTC endpoint difference.", id=row["id"], computed_minutes=elapsed, recorded_minutes=row["duration_minutes"], timezone=source_zone)
            else:
                dated_elapsed_checked += 1
        except (ValueError, TypeError, ZoneInfoNotFoundError):
            # Syntax/date/timezone errors are already independently reported;
            # do not manufacture another conversion from an invalid value.
            elapsed_skips["invalid_input_already_reported"] += 1
    offset_examples = {}
    cutoff = data.get("metadata", {}).get("window_start")
    if cutoff:
        try:
            day = date.fromisoformat(cutoff)
            for zone in ["America/Tijuana", "America/Los_Angeles", "America/Hermosillo", "America/Phoenix", "America/Mazatlan", "America/Mexico_City"]:
                sample = datetime(day.year, day.month, day.day, 12, tzinfo=ZoneInfo(zone))
                offset_examples[zone] = sample.strftime("%z")
        except (ValueError, ZoneInfoNotFoundError):
            pass
    audit.check("dated_clock_elapsed_time", "pass" if not any(e["code"] in {"dated_negative_elapsed", "dated_elapsed_mismatch"} for e in audit.errors) else "fail", exact_dated_rows_checked=dated_elapsed_checked, skipped=dict(elapsed_skips), cutoff_noon_IANA_offsets=offset_examples, method="Explicit source clock basis and matching endpoint IANA zones only; UTC subtraction; extended hours expanded as stated; ambiguous DST folds skipped; no assumed overnight rollover or GuerreroNegro clock conversion.")
    audit.check("canonical_tables", "pass" if not audit.errors else "fail", counts={k: len(v) for k, v in tables.items()}, note="Journey IDs are interpreted as opaque source keys; primary record IDs must be unique. Native source_id fields are not automatically source-ledger FKs.")
    return indexes


def download_schemas(directory, audit):
    directory.mkdir(parents=True, exist_ok=True)
    metadata = []
    for name, url in SCHEMAS.items():
        target = directory/name
        if not target.exists():
            result = subprocess.run(["curl", "--fail", "--location", "--silent", "--show-error", "--max-time", "40", url, "--output", str(target)], capture_output=True, text=True)
            if result.returncode:
                target.unlink(missing_ok=True)
                audit.error("schema_acquisition", "Official schema could not be acquired; schema validation is not claimed.", url=url, detail=result.stderr[-700:])
                return None
        try:
            root = etree.parse(str(target)).getroot()
            if root.tag != "{http://www.w3.org/2001/XMLSchema}schema":
                raise ValueError("Response is not an XSD schema")
        except (etree.XMLSyntaxError, ValueError) as exc:
            audit.error("schema_response", "Downloaded schema is not valid XSD XML.", path=str(target), detail=str(exc))
            return None
        metadata.append(dict(file=name, url=url, sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
    # Local resolver redirects imports without modifying the authoritative schema.
    class LocalResolver(etree.Resolver):
        def resolve(self, system_url, public_id, context):
            name = PurePosixPath(system_url).name
            if name in SCHEMAS:
                return self.resolve_filename(str(directory/name), context)
            return None
    parser = etree.XMLParser(no_network=True, resolve_entities=False)
    parser.resolvers.add(LocalResolver())
    try:
        schema = etree.XMLSchema(etree.parse(str(directory/"ogckml22.xsd"), parser))
    except (etree.XMLSchemaParseError, etree.XMLSyntaxError) as exc:
        audit.error("schema_compile", "Official KML schema imports could not be resolved locally.", detail=str(exc))
        return None
    (directory/"schema_sources.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    audit.check("official_schema_acquisition", "pass", sources=metadata, imports="Unmodified official files; Atom and xAL imports resolved to local files; XML network access disabled.")
    return schema


def extended_data(placemark):
    out = {}
    for d in placemark.findall("k:ExtendedData/k:Data", NS):
        out[d.get("name")] = d.findtext("k:value", default="", namespaces=NS)
    for d in placemark.findall("k:ExtendedData/k:SchemaData/k:SimpleData", NS):
        out[d.get("name")] = d.text or ""
    return out


def local_asset(href, archive_names, parent, audit, context):
    if not href or href.startswith("#"):
        return
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", href) or href.startswith("//"):
        audit.error("external_core_asset", "Core visual asset depends on a network/absolute URL.", href=href, context=context)
        return
    normalized = str(PurePosixPath(href.removeprefix("./")))
    if ".." in PurePosixPath(normalized).parts or normalized.startswith("/"):
        audit.error("unsafe_asset_path", "Asset path escapes its package.", href=href, context=context)
    elif archive_names is not None and normalized not in archive_names:
        audit.error("missing_kmz_asset", "Asset is absent from KMZ.", href=href, context=context)
    elif archive_names is None and not (parent/normalized).is_file():
        audit.error("missing_standalone_asset", "Standalone KML asset is absent beside the KML.", href=href, context=context)


def kml_checks(content, name, schema, indexes, audit, archive_names=None, parent=None):
    parser = etree.XMLParser(resolve_entities=False, no_network=True, huge_tree=True)
    try:
        doc = etree.fromstring(content, parser)
    except etree.XMLSyntaxError as exc:
        audit.error("xml_parse", "KML is not well-formed UTF8 XML.", file=name, detail=str(exc)); return None
    if doc.tag != "{http://www.opengis.net/kml/2.2}kml":
        audit.error("kml_namespace", "KML root namespace is not KML2.2.", file=name)
    if schema is not None:
        valid = schema.validate(doc)
        if not valid:
            audit.error("kml_schema", "KML fails official KML2.2 XSD validation.", file=name, errors=[str(x) for x in list(schema.error_log)[:25]])
        audit.check("kml22_xsd_"+name, "pass" if valid else "fail", validated_with="OGC ogckml22.xsd + local Atom/xAL imports")
    xml_ids = [e.get("id") for e in doc.iter() if e.get("id")]
    duplicates = [k for k, n in Counter(xml_ids).items() if n > 1]
    if duplicates:
        audit.error("xml_id_duplicate", "KML XML IDs are not unique.", file=name, ids=duplicates[:20])
    style_ids = {e.get("id") for e in doc.xpath("//k:Style|//k:StyleMap", namespaces=NS)}
    for e in doc.findall(".//k:styleUrl", NS):
        value = (e.text or "").strip()
        if not value.startswith("#") or value[1:] not in style_ids:
            audit.error("style_reference", "Style is not a resolvable shared local style.", file=name, style_url=value)
    for e in doc.xpath("//k:Style|//k:StyleMap", namespaces=NS):
        if etree.QName(e.getparent()).localname != "Document":
            audit.warn("style_not_document_level", "Shared styles should be direct Document children.", file=name, id=e.get("id"))
    for href in doc.xpath("//k:Icon/k:href/text()", namespaces=NS):
        local_asset(href, archive_names, parent, audit, name)
    if doc.findall(".//k:NetworkLink", NS):
        audit.error("network_link", "Core KML contains a live NetworkLink.", file=name)
    for e in doc.findall(".//k:coordinates", NS):
        for token in (e.text or "").split():
            try:
                check_coordinate(audit, [float(v) for v in token.split(",")], e.getparent().get("id"), name)
            except ValueError:
                audit.error("kml_coordinate_parse", "KML coordinate tuple is not numeric.", file=name, token=token[:100])
    for color in doc.xpath("//k:color/text()", namespaces=NS):
        if not re.fullmatch(r"[0-9a-fA-F]{8}", color):
            audit.error("kml_color", "KML color must be eight aabbggrr hexadecimal digits.", file=name, color=color)
    folders = doc.findall("k:Document/k:Folder", NS)
    numbered = {}
    for f in folders:
        title = f.findtext("k:name", default="", namespaces=NS)
        m = re.match(r"^(\d{2})\b", title)
        if m:
            numbered[m[1]] = f
    missing = sorted(set(f"{i:02}" for i in range(15))-set(numbered))
    if missing:
        audit.error("missing_numbered_layers", "Required independently toggleable numbered layers are missing.", file=name, layers=missing)
    for code in ["07", "08", "09", "10", "13", "14"]:
        if code in numbered and numbered[code].findtext("k:visibility", namespaces=NS) != "0":
            audit.error("default_layer_visibility", "Air/eligibility/excursion/on-demand/uncertain/reference folder must start hidden.", file=name, folder=code)
        if code in numbered:
            for feature in numbered[code].findall(".//k:Placemark", NS):
                has_geometry = any(feature.find("k:"+tag, NS) is not None for tag in ["Point", "LineString", "Polygon", "MultiGeometry", "Model"])
                if has_geometry and feature.findtext("k:visibility", namespaces=NS) != "0":
                    audit.error("default_off_geometry_visibility", "Geometry below a default-off layer must itself explicitly start hidden; Google Earth GUI behavior was independently checked.", file=name, top_layer=code, id=feature.get("id"))
            for folder in numbered[code].findall(".//k:Folder", NS):
                if folder.findtext("k:visibility", namespaces=NS) != "0":
                    audit.error("default_off_folder_visibility", "Descendant folder below a default-off layer must explicitly start hidden.", file=name, top_layer=code, id=folder.get("id"), folder_name=folder.findtext("k:name", namespaces=NS))
    for dense in doc.xpath("//k:Folder[@id='all_stops']", namespaces=NS):
        if dense.findtext("k:visibility", namespaces=NS) != "0":
            audit.error("dense_stop_folder_visibility", "Dense individual stop folder must start hidden.", file=name)
        for pm in dense.findall(".//k:Placemark", NS):
            if pm.findtext("k:visibility", namespaces=NS) != "0":
                audit.error("dense_stop_point_visibility", "Dense stop point must explicitly start hidden.", file=name, id=pm.get("id"))
    ids_by_kind = defaultdict(set)
    geometry_pattern_ids = set()
    mapped_pattern_counts = Counter()
    mapped_stop_counts = Counter()
    placemarks = doc.findall(".//k:Placemark", NS)
    for pm in placemarks:
        ext = extended_data(pm)
        for field, table in [("route_id", "routes"), ("pattern_id", "route_patterns"), ("stop_id", "stops"), ("crossing_id", "crossings")]:
            value = ext.get(field)
            if value:
                ids_by_kind[field].add(value)
                if value not in indexes.get(table, {}):
                    audit.error("kml_canonical_reference", "KML ExtendedData reference is absent from canonical data.", file=name, field=field, value=value)
        if ext.get("pattern_id") and pm.find(".//k:LineString", NS) is not None:
            geometry_pattern_ids.add(ext["pattern_id"])
            mapped_pattern_counts[ext["pattern_id"]] += 1
        if ext.get("stop_id") and pm.find(".//k:Point", NS) is not None:
            mapped_stop_counts[ext["stop_id"]] += 1
        description = pm.findtext("k:description", default="", namespaces=NS)
        if "<script" in description.lower() or "javascript:" in description.lower():
            audit.error("popup_script", "Core popup must not require scripts.", file=name, id=pm.get("id"))
        # Only src assets are required locally; normal source links remain clickable URLs.
        for href in re.findall(r'<img\b[^>]*\bsrc=["\']([^"\']+)', description, re.I):
            local_asset(href, archive_names, parent, audit, name+" popup")
        for line in pm.findall(".//k:LineString", NS):
            gc = ext.get("geometry_class")
            if gc not in {"schematic_connection", None} and line.findtext("k:altitudeMode", default="clampToGround", namespaces=NS) != "clampToGround":
                audit.error("land_altitude", "Land route shape is not clamped to ground.", file=name, id=pm.get("id"))
    expected_patterns = {k for k, r in indexes.get("route_patterns", {}).items() if r.get("geometry") and r["geometry"].get("type") in {"LineString", "MultiLineString"}}
    unmapped = expected_patterns-geometry_pattern_ids
    if unmapped:
        audit.error("shape_omission", "Canonical route shapes are missing from KML LineStrings.", file=name, count=len(unmapped), pattern_ids=sorted(unmapped)[:30])
    expected_points = {k for k, r in indexes.get("stops", {}).items() if r.get("lon") is not None and r.get("lat") is not None}
    missing_stops = expected_points-ids_by_kind["stop_id"]
    if missing_stops:
        audit.error("stop_omission", "Located canonical stop points are absent from KML.", file=name, count=len(missing_stops), stop_ids=sorted(missing_stops)[:30])
    duplicate_patterns = [key for key, count in mapped_pattern_counts.items() if count > 1]
    duplicate_stops = [key for key, count in mapped_stop_counts.items() if count > 1]
    if duplicate_patterns:
        audit.error("duplicate_mapped_pattern", "Canonical pattern geometry appears in more than one map feature/home.", file=name, pattern_ids=duplicate_patterns[:30], count=len(duplicate_patterns))
    if duplicate_stops:
        audit.error("duplicate_mapped_stop", "Canonical stop point appears in more than one map feature; move its canonical home instead of duplicating geometry.", file=name, stop_ids=duplicate_stops[:30], count=len(duplicate_stops))
    audit.check("kml_content_"+name, "pass", placemarks=len(placemarks), xml_ids=len(xml_ids), shared_styles=len(style_ids), top_level_folders=len(folders), canonical_references={k: len(v) for k, v in ids_by_kind.items()}, mapped_pattern_shapes=len(geometry_pattern_ids))
    return dict(xml_ids=set(xml_ids), placemarks=len(placemarks), geometry_pattern_ids=geometry_pattern_ids)


def csv_checks(directory, data, audit):
    errors_before = len(audit.errors)
    files = {p.stem: p for p in directory.rglob("*.csv")}
    for table, records in data.items():
        if not isinstance(records, list):
            continue
        path = files.get(table)
        if path is None:
            audit.error("missing_csv", "Normalized canonical table has no companion CSV.", table=table); continue
        try:
            with path.open(encoding="utf-8-sig", newline="") as handle:
                reader = csv.DictReader(handle)
                exported = list(reader)
            if len(exported) != len(records):
                audit.error("csv_count", "CSV row count differs from canonical table.", table=table, canonical=len(records), csv=len(exported))
            if records and "id" in (reader.fieldnames or []):
                original = {r["id"] for r in records}
                actual = {r["id"] for r in exported}
                if original != actual:
                    audit.error("csv_identity", "CSV IDs differ from canonical IDs.", table=table, missing=sorted(original-actual)[:10], extra=sorted(actual-original)[:10])
        except (OSError, UnicodeDecodeError, csv.Error) as exc:
            audit.error("csv_read", "CSV could not be read as UTF8.", table=table, detail=str(exc))
    audit.check("utf8_csv_reimport", "pass" if len(audit.errors) == errors_before else "fail", files_inspected=len(files))


def gis_checks(directory, kml_path, indexes, audit):
    try:
        import fiona
        from shapely.geometry import shape
    except ImportError as exc:
        audit.error("gis_reader_unavailable", "Fiona/GDAL GIS reimport could not run.", detail=str(exc)); return
    outputs = list(directory.rglob("*.gpkg"))+list(directory.rglob("*.geojson"))
    if not any(p.suffix == ".gpkg" for p in outputs):
        audit.error("missing_geopackage", "No delivered GeoPackage found.")
    if not any(p.suffix == ".geojson" for p in outputs):
        audit.warn("no_geojson", "No companion GeoJSON to reimport; GeoPackage is the lossless geospatial format.")
    for path in outputs:
        try:
            errors_before = len(audit.errors)
            layers = fiona.listlayers(str(path))
            layer_results = []
            for layer in layers:
                count = 0
                invalid = 0
                null_geometries = 0
                matched_ids = set()
                canonical_table = {"route_geometries": "route_patterns", "located_stop_points": "stops", "located_stops": "stops"}.get(layer, layer if layer in indexes else None)
                with fiona.open(str(path), layer=layer) as reader:
                    crs = str(reader.crs)
                    for feature in reader:
                        count += 1
                        geometry = feature["geometry"]
                        props = dict(feature["properties"])
                        if canonical_table and props.get("id") in indexes[canonical_table]:
                            matched_ids.add(props["id"])
                        # Read the feature's actual canonical identity; do not
                        # infer identity from a Fiona integer feature number.
                        candidate_ids = [props.get(k) for k in ["canonical_id", "pattern_id", "stop_id", "record_id", "id"] if props.get(k)]
                        matches = [(table, key) for key in candidate_ids for table in ["route_patterns", "stops", "routes", "crossings"] if key in indexes.get(table, {})]
                        if matches:
                            table, key = matches[0]
                            # Foreign IDs on a non-spatial normalized table
                            # must not inflate that table's own identity set.
                            if canonical_table is None or table == canonical_table:
                                matched_ids.add(key)
                            original = indexes[table][key]
                            if geometry and table == "route_patterns" and original.get("geometry"):
                                imported, expected = shape(dict(geometry)), shape(original["geometry"])
                                if not (imported.equals_exact(expected, 1e-7) or imported.equals(expected)):
                                    audit.error("gis_shape_changed", "GIS export changed the canonical route shape.", file=path.name, layer=layer, pattern_id=key)
                            if geometry and table == "stops" and original.get("lon") is not None:
                                coordinates = list(coordinate_pairs(dict(geometry)))
                                if len(coordinates) != 1 or max(abs(coordinates[0][0]-original["lon"]), abs(coordinates[0][1]-original["lat"])) > 1e-7:
                                    audit.error("gis_stop_changed", "GIS export changed the canonical point coordinate.", file=path.name, layer=layer, stop_id=key)
                        if geometry:
                            geom = dict(geometry)
                            for coordinate in coordinate_pairs(geom):
                                check_coordinate(audit, coordinate, feature["id"], path.name+":"+layer)
                            if not shape(geom).is_valid:
                                invalid += 1
                        else:
                            null_geometries += 1
                if invalid:
                    audit.error("invalid_gis_geometry", "GIS reader found invalid geometry.", file=path.name, layer=layer, count=invalid)
                if canonical_table and count:
                    all_ids = set(indexes[canonical_table])
                    located_ids = {key for key, row in indexes[canonical_table].items() if row.get("geometry") or (row.get("lon") is not None and row.get("lat") is not None)}
                    # A normalized layer may retain unlocated rows with NULL
                    # geometry, or its spatial companion may contain located
                    # rows only. Either must be complete for its declared set.
                    allowed = [all_ids, located_ids] if located_ids else [all_ids]
                    if matched_ids not in allowed:
                        audit.error("gis_identity_parity", "Named GIS layer does not contain the complete canonical or complete located record set.", file=path.name, layer=layer, exported_matched=len(matched_ids), canonical=len(all_ids), located=len(located_ids), missing_sample=sorted((located_ids or all_ids)-matched_ids)[:15])
                layer_results.append(dict(layer=layer, count=count, invalid=invalid, null_geometries=null_geometries, crs=crs))
            if path.suffix == ".gpkg":
                with sqlite3.connect(path) as conn:
                    integrity = conn.execute("PRAGMA integrity_check").fetchone()[0]
                    fk_errors = conn.execute("PRAGMA foreign_key_check").fetchall()
                    if integrity != "ok" or fk_errors:
                        audit.error("gpkg_sqlite_integrity", "GeoPackage SQLite integrity/FK check failed.", file=path.name, integrity=integrity, foreign_key_errors=fk_errors[:10])
            audit.check("gdal_import_"+path.name, "pass" if len(audit.errors) == errors_before else "fail", reader="Fiona/GDAL", layers=layer_results)
        except Exception as exc:
            audit.error("gis_import", "Delivered geospatial file failed GIS reimport.", file=path.name, detail=str(exc))
    driver = next((d for d in ["LIBKML", "KML"] if d in fiona.supported_drivers), None)
    if not driver:
        audit.check("gdal_kml_import", "not_available", reason="Installed Fiona/GDAL driver list exposes neither KML nor LIBKML; XML/XSD validation is a separate test.")
    elif kml_path:
        try:
            layers = fiona.listlayers(str(kml_path))
            counts = {}
            for layer in layers:
                with fiona.open(str(kml_path), layer=layer, driver=driver) as reader:
                    counts[layer] = len(reader)
            audit.check("gdal_kml_import", "pass", driver=driver, layers=counts)
        except Exception as exc:
            audit.error("gdal_kml_import", "Available KML driver failed to import delivered KML.", driver=driver, detail=str(exc))


def write_report(audit, directory, data, scope):
    report = dict(status="passed" if not audit.errors else "failed", validation_scope=scope, execution_date=datetime.now(ZoneInfo("America/Los_Angeles")).isoformat(), research_cutoff=data.get("metadata", {}).get("cutoff"), errors=audit.errors, warnings=audit.warnings, checks=audit.checks, viewer_testing={"Google Earth Pro": "Not performed by this validator; see separate actual viewer evidence if supplied.", "QGIS": "Not performed by this validator; Fiona/GDAL import results are reported separately."}, limitations=["Programmatic source references do not establish that a vehicle operated.", "No complete journey-planning engine, live wait model or guaranteed transfer is asserted.", "Actual operational reliability, route completeness and current accessibility require evidence beyond file validation."])
    directory.mkdir(parents=True, exist_ok=True)
    (directory/"validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# Delivery validation", "", f"Status: **{report['status']}**. Scope: {scope}. Research cutoff: {report['research_cutoff']}.", "", f"{len(audit.errors)} material errors; {len(audit.warnings)} warnings.", "", "## Checks", ""]
    for check in audit.checks:
        lines.append(f"- {check['name']}: {check['result']}.")
    for label, records in [("Material errors", audit.errors), ("Warnings", audit.warnings)]:
        lines.extend(["", "## "+label, ""])
        if not records:
            lines.append("None.")
        for r in records[:100]:
            lines.append("- `"+r["code"]+"`: "+r["message"]+" "+json.dumps({k: v for k, v in r.items() if k not in {"code", "message"}}, ensure_ascii=False))
        if len(records) > 100:
            lines.append(f"Additional records are in validation.json ({len(records)} total).")
    lines.extend(["", "## Actual tests and limits", "", "This validator parses KML XML, validates the official KML2.2 schema when acquired, resolves package assets and IDs, checks canonical relationships and passenger-data quantities, reimports CSV and available geospatial outputs through Fiona/GDAL, and checks SQLite integrity. It does not open a graphical viewer or observe service operation. An image or generated map is not independent operating evidence.", ""])
    (directory/"validation.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(dict(status=report["status"], scope=scope, errors=len(audit.errors), warnings=len(audit.warnings), report=str(directory/"validation.json")), indent=2))


def self_test():
    """Exercise real failure modes without changing any delivered data/report."""
    original = {
        "sources": [dict(id="test_source", url="https://example.invalid/source", retrieved_at="2026-11-01")],
        "operators": [dict(id="test_operator", name="Validator fixture", agency_timezone="America/Tijuana")],
        "routes": [dict(id="test_route", name="Validator fixture route", operator_id="test_operator", source_ids=["test_source"], eligibility="unrestricted public")],
        "route_patterns": [dict(id="test_pattern", route_id="test_route", geometry_class="source_vector", geometry=dict(type="LineString", coordinates=[[-115.50, 32.60], [-115.49, 32.61]]), source_ids=["test_source"])],
        "stops": [dict(id="test_stop", name="Fixture point", lon=-115.50, lat=32.60, source_ids=["test_source"])],
        "service_calendars": [dict(id="test_calendar", start_date="2026-11-01", end_date="2026-11-28")],
        "departures_or_frequency_bands": [dict(id="test_departure", route_id="test_route", pattern_id="test_pattern", departure_time="27:05:00", source_ids=["test_source"])],
        "fares": [dict(id="test_fare", route_id="test_route", amount=10, currency="MXN", evidence_type="reported", source_ids=["test_source"])],
    }
    baseline = Audit()
    canonical_checks(original, baseline)
    tests = [dict(name="valid_fixture_and_GTFS_extended_hours", passed=not baseline.errors)]
    mutations = [
        ("projected_coordinate_misused_as_longitude", "coordinate_range", lambda d: d["stops"][0].update(lon=662369.7849)),
        ("broken_operator_foreign_key", "foreign_key", lambda d: d["routes"][0].update(operator_id="nonexistent_operator")),
        ("impossible_ISO_calendar_date", "date_format", lambda d: d["service_calendars"][0].update(start_date="2026-02-30")),
        ("malformed_extended_hour_clock", "clock_format", lambda d: d["departures_or_frequency_bands"][0].update(departure_time="27:80:00")),
        ("duplicate_stable_id", "duplicate_id", lambda d: d["stops"].append(dict(d["stops"][0]))),
        ("unexplained_zero_fare", "unexplained_zero_fare", lambda d: d["fares"][0].update(amount=0)),
        ("negative_numeric_fare", "numeric_range", lambda d: d["fares"][0].update(amount=-10)),
    ]
    for name, expected, mutate in mutations:
        changed = copy.deepcopy(original)
        mutate(changed)
        audit = Audit()
        canonical_checks(changed, audit)
        codes = sorted({row["code"] for row in audit.errors})
        tests.append(dict(name=name, passed=expected in codes, expected_error=expected, detected_errors=codes))

    def symbol_only_fixture(symbol="$"):
        changed = copy.deepcopy(original)
        changed["fares"][0].update(currency=None, currency_symbol_original=symbol,
            amount_original=symbol+"10", notes="Published source amount; ISO currency is unknown.")
        changed["sources"][0]["notes"] = "Original printed symbol retained; ISO currency is not specified."
        return changed

    for name, symbol, fare_note, source_note in [
        ("qualified_original_dollar_amount_without_invented_ISO", "$", "Published source amount only; '$' has no printed ISO currency.", "No effective date or ISO currency printed; currency remains null."),
        ("qualified_ambiguous_unicode_yen_symbol", "¥", "Currency code is unconfirmed; printed amount retained.", "ISO currency is unknown; source prints only a symbol."),
    ]:
        changed = symbol_only_fixture(symbol)
        changed["fares"][0]["notes"] = fare_note
        changed["sources"][0]["notes"] = source_note
        audit = Audit()
        canonical_checks(changed, audit)
        qualified_count = next(x["qualified_symbol_only_fares"] for x in audit.checks if x["name"] == "fare_currency_provenance")
        tests.append(dict(name=name, passed=not audit.errors and qualified_count == 1,
            detected_errors=[e["code"] for e in audit.errors], qualified_symbol_only_fares=qualified_count))

    currency_mutations = [
        ("unexplained_missing_currency", lambda d: d["fares"][0].pop("currency")),
        ("blank_currency_not_explicit_null", lambda d: d["fares"][0].update(currency="")),
        ("unsupported_currency_not_excused_by_symbol", lambda d: d["fares"][0].update(currency="BTC")),
        ("missing_original_currency_symbol", lambda d: d["fares"][0].pop("currency_symbol_original")),
        ("currency_code_is_not_a_printed_symbol", lambda d: d["fares"][0].update(currency_symbol_original="MXN", amount_original="MXN10")),
        ("missing_original_printed_amount", lambda d: d["fares"][0].pop("amount_original")),
        ("original_amount_symbol_disagrees", lambda d: d["fares"][0].update(amount_original="¥10")),
        ("unrelated_uncertainty_not_currency_qualification", lambda d: d["fares"][0].update(notes="Operating dates are unknown; fare currency confirmed.")),
        ("source_qualification_without_fare_qualification", lambda d: d["fares"][0].pop("notes")),
        ("fare_qualification_without_source_qualification", lambda d: d["sources"][0].pop("notes")),
        ("no_currency_source_provenance", lambda d: d["fares"][0].update(source_ids=[])),
        ("unresolved_currency_source_provenance", lambda d: d["fares"][0].update(source_ids=["missing_source"])),
        ("source_without_public_URL", lambda d: d["sources"][0].pop("url")),
        ("source_without_retrieval_date", lambda d: d["sources"][0].pop("retrieved_at")),
    ]
    for name, mutate in currency_mutations:
        changed = symbol_only_fixture()
        mutate(changed)
        audit = Audit()
        canonical_checks(changed, audit)
        codes = sorted({row["code"] for row in audit.errors})
        tests.append(dict(name=name, passed="fare_currency" in codes,
            expected_error="fare_currency", detected_errors=codes))
    def point(id,journey,sequence,clock,day=None):
        return dict(id=id,journey_id=journey,pattern_id="test_pattern",stop_id="test_stop",stop_sequence=sequence,departure_time=clock,departure_date=day,timezone="America/Tijuana",source_ids=["test_source"])
    cases=[
        ("separate_journeys_sharing_one_pattern",[
            point("a1","a",1,"08:00:00"),point("a2","a",2,"09:00:00"),
            point("b1","b",1,"07:00:00"),point("b2","b",2,"08:00:00")],False),
        ("explicit_next_day_timepoints",[
            point("a1","a",1,"23:50:00","2026-11-03"),point("a2","a",2,"00:20:00","2026-11-04")],False),
        ("real_same_journey_dated_regression",[
            point("a1","a",1,"08:00:00","2026-11-03"),point("a2","a",2,"07:50:00","2026-11-03")],True),
    ]
    for name,timepoints,expect_regression in cases:
        changed=copy.deepcopy(original);changed["stop_times"]=timepoints
        audit=Audit();canonical_checks(changed,audit)
        detected=any(e["code"]=="unflagged_time_regression" for e in audit.errors)
        tests.append(dict(name=name,passed=detected==expect_regression,expected_regression=expect_regression,detected_errors=[e["code"] for e in audit.errors]))
    result = dict(status="passed" if all(t["passed"] for t in tests) else "failed", tests=tests, delivered_data_modified=False)
    print(json.dumps(result, indent=2))
    return result["status"] != "passed"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--canonical", type=Path, default=ROOT/"data/canonical.json")
    parser.add_argument("--output", type=Path, default=ROOT/"output")
    parser.add_argument("--schema-dir", type=Path, default=ROOT/"research/schema")
    parser.add_argument("--canonical-only", action="store_true")
    parser.add_argument("--self-test", action="store_true", help="Run failure-detection fixtures without changing delivered data or validation reports.")
    parser.add_argument("--wait-seconds", type=int, default=0)
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    deadline = time.monotonic()+max(0, args.wait_seconds)
    expected_kml = args.output/"Baja_California_Transporte_Publico.kml"
    while (not args.canonical.exists() or (not args.canonical_only and not expected_kml.exists())) and time.monotonic() < deadline:
        time.sleep(min(1, max(0, deadline-time.monotonic())))
    audit = Audit()
    if not args.canonical.exists():
        audit.error("canonical_missing", "Canonical dataset is absent.", path=str(args.canonical))
        write_report(audit, args.output, {}, "canonical_missing")
        return 1
    try:
        data = json.loads(args.canonical.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        audit.error("canonical_parse", "Canonical JSON cannot be read.", detail=str(exc))
        write_report(audit, args.output, {}, "canonical_parse_failure")
        return 1
    indexes = canonical_checks(data, audit)
    if args.canonical_only:
        write_report(audit, args.output, data, "canonical_only_no_delivery_claim")
        return bool(audit.errors)
    schema = download_schemas(args.schema_dir, audit)
    kml_files = list(args.output.glob("*.kml"))
    if not kml_files:
        audit.error("missing_kml", "Standalone primary KML is missing.")
    kml_info = {}
    for path in kml_files:
        kml_info[path.stem] = kml_checks(path.read_bytes(), path.name, schema, indexes, audit, parent=path.parent)
    kmz_files = list(args.output.glob("*.kmz"))
    if not kmz_files:
        audit.error("missing_kmz", "Self-contained KMZ is missing.")
    for path in kmz_files:
        try:
            with zipfile.ZipFile(path) as archive:
                names = set(archive.namelist())
                if "doc.kml" not in names:
                    audit.error("kmz_root", "KMZ must contain doc.kml at archive root.", file=path.name); continue
                if archive.testzip():
                    audit.error("kmz_crc", "KMZ contains a corrupt member.", file=path.name)
                info = kml_checks(archive.read("doc.kml"), path.name+"/doc.kml", schema, indexes, audit, archive_names=names, parent=path.parent)
                standalone = kml_info.get(path.stem)
                if info and standalone and (info["xml_ids"] != standalone["xml_ids"] or info["geometry_pattern_ids"] != standalone["geometry_pattern_ids"] or info["placemarks"] != standalone["placemarks"]):
                    audit.error("kmz_kml_parity", "Standalone KML and KMZ do not contain equivalent canonical features.", file=path.name)
        except (zipfile.BadZipFile, OSError) as exc:
            audit.error("kmz_read", "KMZ cannot be opened.", file=path.name, detail=str(exc))
    csv_checks(args.output, data, audit)
    gis_checks(args.output, kml_files[0] if kml_files else None, indexes, audit)
    write_report(audit, args.output, data, "canonical_and_full_delivery")
    return bool(audit.errors)


if __name__ == "__main__":
    sys.exit(main())
