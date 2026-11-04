#!/usr/bin/env python3
"""Render actual KML popup HTML in an offline headless browser.

This checks browser layout and preservation of dated passenger facts. It does
not exercise Google Earth's balloon renderer or establish service operation.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

from lxml import etree
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
NS = {"k": "http://www.opengis.net/kml/2.2"}
CASES = [
    ("tijuana", "tj_anb5pn_catalog_pattern"),
    ("ensenada", "mg_route_ens_popular_juarez_catalog"),
    ("mexicali", "mg_route_rutas_masivo26_1_published"),
    ("odm_overnight", "ei_odm_route_tijuana_uruapan_outbound"),
    ("clickbus_multiday", "ei_cb_route_ts_elite_ciudad_de_mexico_ensenada_outbound_elite_select_primera"),
    ("cbx", "ts_limo_cbx_la_outbound"),
    ("asg", "core_asg_ensenada_cedros_guerrero_ENS_ICD"),
    ("playas_ruta2_bus", "enruta_pattern_1f221ba7-16c7-40cb-9322-f84c1e17348e"),
    ("abc_la_linea", "smr_abc_coastal_outbound"),
    ("amarillos_circuit", "cn_amarillos_tecate_1_public_map_circuit"),
    ("colef_playas", "cc_colef_pattern_4"),
    ("colef_centro_conflict", "cc_colef_pattern_26"),
    ("costa_oro_conflict", "cs_cdo_tijuana_oaxaca_published_outbound"),
    ("comunder601_friday", "core_comunder_27_matutino"),
    ("taxigap_airport", "ag_tij_taxigap_airport_reference"),
]
CONTINUATION_CASES = {name for name, _ in CASES[7:]}


def normalized(text):
    return " ".join(text.split()).casefold()


def passenger_checks(name, pattern, route, page, body, displayed, cells,
                     date_column, arrival_column, data):
    """Check qualifications in actual rendered fields, not incidental footnotes."""
    checks = []

    def check(field, passed, expected):
        checks.append(dict(field=field, present=bool(passed), expected=expected))

    def paragraph(label):
        matching = page.locator("p").filter(has=page.locator("b", has_text=label))
        return matching.first.inner_text() if matching.count() else ""

    def metadata_cell(label):
        matching = page.locator("tr").filter(has=page.locator("th", has_text=label))
        return matching.first.locator("td").inner_text() if matching.count() else ""

    if name not in CONTINUATION_CASES:
        return checks
    text = normalized(body)
    eligibility = metadata_cell("Who may use it / acceso")
    check("canonical_eligibility_visible",
          normalized(route.get("eligibility", "")) in normalized(eligibility) and bool(eligibility),
          route.get("eligibility"))
    check("research_cutoff_visible", data["metadata"]["cutoff"] in body,
          data["metadata"]["cutoff"])
    duration = paragraph("How long / duración:")
    fare_heading = page.locator("p").filter(has=page.locator("b", has_text="Cost / tarifa:"))
    fare_text = fare_heading.first.inner_text() if fare_heading.count() else ""
    fare_list = fare_heading.first.locator("xpath=following-sibling::*[1][self::ul]") if fare_heading.count() else None
    if fare_list is not None and fare_list.count():fare_text += " " + fare_list.inner_text()

    if name == "playas_ruta2_bus":
        check("corrected_bus_identity", route["id"] == "smr_azulyblanco_playas_centro_bus2" and route["mode"] == "local_bus" and "bus" in page.locator("h2").first.inner_text().casefold(),
              "Separate Azul y Blanco bus identity, not a confirmed shared taxi")
        check("taxi_identity_conflict_exposed", "taxi" in text and "unresolved" in text,
              "TBACPL bus/taxi identity unresolved; no extra vehicle assumed")
        check("taxi_clocks_not_transferred", not displayed and "no clock departures or frequency invented" in text,
              "No current bus clock or taxi night/headway transfer")
        check("community_fare_qualified", "15" in fare_text and "MXN" in fare_text and "catalog" in fare_text.casefold() and "not a current quotation" in text,
              "15 MXN catalog fare, current applicability unverified")

    elif name == "abc_la_linea":
        historical = [s for s in data["departures_or_frequency_bands"] if s.get("pattern_id") == pattern["id"] and "historical" in str(s.get("status", ""))]
        check("ordinary_terminal_identity", "La Línea" in body and "airport" in text,
              "La Línea is distinct from the airport pattern")
        check("partial_geometry_limits_visible", pattern.get("geometry_is_partial") is True and "partial" in text and "urban approaches" in text and "rosarito" in text,
              "Partial MEX1D geography; urban terminal approaches/Rosarito spur unresolved")
        check("historical_clocks_not_current", bool(historical) and not displayed and "historical timetable rows" in text,
              "Historical guide windows excluded from current schedule table")
        check("historical_fare_qualified", "215" in fare_text and "historical" in fare_text.casefold() and "not current" in fare_text.casefold(),
              "Historical 2025 guide quote, not a current fare")

    elif name == "amarillos_circuit":
        check("whole_source_circuit_preserved", pattern.get("direction") == "source_complete_circuit_not_directionally_split" and "whole original source circuit" in text and "no reversal" in text,
              "Whole published circuit, no invented reverse or directional split")
        check("current_calendar_unknown", not displayed and "no clock departures or frequency invented" in text,
              "No timetable inferred from source geometry")
        check("fare_unknown_not_zero", "unknown; not zero" in fare_text.casefold(),
              "No invented fare or verified current prepaid-card acceptance")

    elif name in ["colef_playas", "colef_centro_conflict"]:
        check("institutional_admission_qualified", "institutional" in normalized(eligibility) and "unknown" in normalized(eligibility) and "walk-up" in normalized(eligibility),
              "Institutional eligibility; current admission/credential procedure unknown")
        check("undated_weekday_template", bool(displayed) and all(not s.get("service_date") for s in displayed) and all(token in " ".join(c[date_column] for c in cells if date_column >= 0 and len(c) > date_column) for token in ["Mon", "Tue", "Wed", "Thu", "Fri"]) and "term" in text and "unconfirmed" in text,
              "Published Monday–Friday template, actual term/holidays unconfirmed")
        check("published_elapsed_time_qualified", "published endpoint elapsed time" in duration.casefold() and "not observed running time" in text,
              "Published endpoint clock difference, not field running time")
        check("fare_unknown_not_free", "unknown; not zero" in fare_text.casefold(),
              "Institutional service not assumed free")
        if name == "colef_playas":
            check("missing_pickup_extent_visible", "partial source extent" in text and "unlocated" in text,
                  "Two early Playas pickup references remain unlocated/undrawn")
        else:
            check("competing_clocks_visible", "08:15" in body and "08:30" in body and "conflict" in text and "unresolved" in text,
                  "08:15 detail versus 08:30 homepage, both retained and unresolved")

    elif name == "costa_oro_conflict":
        check("source_arrivals_not_normalized", bool(displayed) and all(all(s.get(key) is None for key in ["arrival_time", "arrival_date", "arrival_day_offset", "duration_minutes"]) for s in displayed),
              "Canonical arrival/date/day-offset/duration withheld")
        check("arrival_cells_unknown", bool(cells) and all(arrival_column >= 0 and len(c) > arrival_column and "unknown" in c[arrival_column].casefold() for c in cells),
              "Every rendered arrival cell marked unknown")
        check("duration_marked_unknown", "unknown" in duration.casefold() and "min" not in duration.casefold(),
              "No impossible 120-minute duration presented as travel advice")
        check("timing_conflict_explained", "impossible" in text and "withheld" in text and "cached" in text,
              "Impossible source timing and potentially stale listings exposed")
        check("displayed_seller_fare", "3616" in fare_text and "MXN" in fare_text,
              "3,616 MXN seller display quote, rather than 3,200 base")

    elif name == "comunder601_friday":
        calendar = next(c for c in data["service_calendars"] if c["id"] == pattern["calendar_id"])
        dates = " ".join(c[date_column] for c in cells if date_column >= 0 and len(c) > date_column)
        check("friday_calendar_not_sunday", calendar.get("friday") is True and calendar.get("sunday") is False and "Fri" in dates and "Sun" not in dates,
              "Friday source calendar distinct from Sunday return")
        check("school_term_unknown", calendar.get("start_date") is None and calendar.get("end_date") is None and "unknown" in dates.casefold() and "school" in text,
              "No actual school-term dates certified")
        check("source_clock_conflict_visible", "17:15" in body and "17:00" in body and "unresolved" in text,
              "Operator 17:15 versus procurement 17:00 retained")
        check("selected_registered_age_policy", "14–29" in eligibility and "registration" in eligibility.casefold() and "approval" in eligibility.casefold(),
              "Selected registered/approved students aged 14–29, not general public")
        check("geometry_orientation_conflict_visible", "orientation" in text and "conflict" in text,
              "Friday source polyline orientation conflict remains exposed")

    elif name == "taxigap_airport":
        fares = [f for f in data["fares"] if f.get("route_id") == route["id"]]
        fare_notes = fare_heading.first.locator("xpath=following-sibling::p[1]").inner_text() if fare_heading.count() else ""
        fare_context = normalized(fare_text + " " + fare_notes)
        currency_qualified = any(phrase in fare_text.casefold() for phrase in ["currency unknown", "currency not stated", "currency unspecified", "currency unconfirmed", "currency: unknown"])
        check("tariff_currency_explicitly_unknown", bool(fares) and all(f.get("currency") is None for f in fares) and currency_qualified and not re.search(r"\bNone\b", fare_text) and "MXN" not in fare_text,
              "'$' source amounts retain unknown ISO currency; no literal None or inferred MXN")
        labels = fares[0].get("destination_labels_original", []) if fares else []
        check("source_destination_labels_visible", len(labels) >= 2 and all(label in body for label in labels[:2]),
              labels[:2])
        check("billing_unit_uncertainty_visible", any(phrase in fare_context for phrase in ["billing unit unknown", "billing unit not explicitly stated", "billing unit not stated", "billing unit unverified", "billing unit unspecified"]),
              "Vehicle-column source amount; passenger/vehicle billing unit not assumed")
        check("tariff_labels_not_stops", "destination labels" in text and "not" in text and "stops" in text,
              "Tariff destinations are labels, not newly invented boarding stops or route families")
        check("counter_hours_not_departures", not displayed and "no clock departures or frequency invented" in text,
              "No schedule/frequency inferred from 24-hour directory/counter hours")
        check("airport_point_reference_only", pattern.get("geometry") is None and "reference" in text and "no point is a verified booth" in text,
              "Existing airport point is a reference, not a new taxi booth/rank/curb")
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kml", type=Path, default=ROOT / "output/Baja_California_Transporte_Publico.kml")
    parser.add_argument("--canonical", type=Path, default=ROOT / "data/canonical.json")
    parser.add_argument("--browser-executable", type=Path, help="Optional Chromium/Chrome executable; otherwise use the installed Chrome app or Playwright browser.")
    args = parser.parse_args()
    raw = args.kml.read_bytes()
    tree = etree.fromstring(raw)
    canonical_raw = args.canonical.read_bytes()
    data = json.loads(canonical_raw)
    patterns = {p["id"]: p for p in data["route_patterns"]}
    routes = {r["id"]: r for r in data["routes"]}
    schedules = data["departures_or_frequency_bands"]
    previews = ROOT / "output/previews"
    audits = ROOT / "output/audits"
    previews.mkdir(parents=True, exist_ok=True)
    audits.mkdir(parents=True, exist_ok=True)
    rows = []
    with sync_playwright() as pw:
        executable = args.browser_executable
        chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
        if executable is None and chrome.exists():executable = chrome
        browser = pw.chromium.launch(headless=True, args=["--disable-gpu"], **({"executable_path": str(executable)} if executable else {}))
        for name, pattern_id in CASES:
            placemarks = tree.xpath("//k:Placemark[@id=$id]", namespaces=NS, id="pattern_" + pattern_id)
            if len(placemarks) != 1:
                raise ValueError("Missing or duplicate KML popup: " + pattern_id)
            fragment = placemarks[0].findtext("k:description", namespaces=NS)
            kml_route_id = placemarks[0].findtext("k:ExtendedData/k:Data[@name='route_id']/k:value", namespaces=NS)
            page = browser.new_page(viewport={"width": 680, "height": 900}, device_scale_factor=1)
            page.route("**/*", lambda route: route.abort())
            document = "<!doctype html><meta charset='utf-8'><title>KML popup browser QA</title>" + fragment
            page.set_content(document, wait_until="load")
            body = page.locator("body").inner_text()
            measurements = []
            for width in [480, 680]:
                page.set_viewport_size({"width": width, "height": 900})
                measurements.append(page.evaluate("""() => ({
                    viewport_width: innerWidth,
                    document_width: document.documentElement.scrollWidth,
                    body_width: document.body.scrollWidth,
                    document_height: document.documentElement.scrollHeight,
                    horizontal_overflow_px: Math.max(0, document.documentElement.scrollWidth-innerWidth),
                    table_widths: Array.from(document.querySelectorAll('table')).map(t => Math.round(t.getBoundingClientRect().width)),
                    clipped_text_cell_count: Array.from(document.querySelectorAll('th,td,p,li')).filter(el =>
                        el.clientWidth>0 && el.scrollWidth>el.clientWidth+1 && ['hidden','clip'].includes(getComputedStyle(el).overflowX)
                    ).length
                })"""))
            page.set_viewport_size({"width": 680, "height": 900})
            page.wait_for_timeout(150)
            image = previews / ("popup_" + name + ".png")
            page.screenshot(path=str(image), full_page=True, animations="disabled")
            displayed = [s for s in schedules if s.get("pattern_id") == pattern_id and "historical" not in str(s.get("status", ""))][:12]
            schedule_table = page.locator("table").filter(has=page.locator("th", has_text="Date/calendar"))
            headers = schedule_table.locator("tr").first.locator("th").all_inner_texts() if schedule_table.count() else []
            cells = schedule_table.locator("tr").evaluate_all("rs=>rs.slice(1).map(r=>Array.from(r.querySelectorAll('td')).map(c=>c.innerText))") if schedule_table.count() else []
            cells = [row for row in cells if len(row) == len(headers)]
            date_column = next((i for i, label in enumerate(headers) if "date/calendar" in label.lower()), -1)
            departure_column = next((i for i, label in enumerate(headers) if "departure" in label.lower()), -1)
            arrival_column = next((i for i, label in enumerate(headers) if "arrival" in label.lower()), -1)
            dated_checks = []
            for index, schedule in enumerate(displayed):
                row_cells = cells[index] if index < len(cells) else []
                for key in ["service_date", "arrival_date", "departure_time", "arrival_time"]:
                    if schedule.get(key):
                        column = date_column if key == "service_date" else departure_column if key == "departure_time" else arrival_column
                        dated_checks.append({"schedule_id": schedule["id"], "field": key, "value": schedule[key], "present": column >= 0 and len(row_cells) > column and str(schedule[key]) in row_cells[column]})
                if schedule.get("arrival_time") and not schedule.get("arrival_date") and schedule.get("arrival_day_offset") is not None:
                    value = "day +" + str(schedule["arrival_day_offset"])
                    dated_checks.append({"schedule_id": schedule["id"], "field": "arrival_day_offset", "value": value, "present": arrival_column >= 0 and len(row_cells) > arrival_column and value in row_cells[arrival_column]})
            fact_checks = passenger_checks(name, patterns[pattern_id], routes[patterns[pattern_id]["route_id"]], page, body, displayed, cells, date_column, arrival_column, data)
            fact_checks.append(dict(field="kml_route_identity_matches_canonical", present=kml_route_id == patterns[pattern_id]["route_id"], expected=patterns[pattern_id]["route_id"]))
            detail = previews / ("popup_" + name + "_schedule.png")
            # Reload identical HTML after the full-page capture so its temporary
            # viewport painting cannot leave stale tiles in the detail image.
            page.set_content(document, wait_until="load")
            if schedule_table.count():schedule_table.evaluate("el=>el.scrollIntoView({block:'start'})")
            elif page.locator("table").count() > 1:page.locator("table").nth(1).evaluate("el=>el.scrollIntoView({block:'start'})")
            page.wait_for_timeout(300)
            page.screenshot(path=str(detail), animations="disabled")
            rows.append({
                "case": name, "pattern_id": pattern_id,
                "route_id": patterns[pattern_id]["route_id"],
                "kml_route_id": kml_route_id,
                "popup_sha256": hashlib.sha256(fragment.encode()).hexdigest(),
                "html_characters": len(fragment), "text_characters": len(body),
                "measurements": measurements,
                "dated_schedule_checks": dated_checks,
                "passenger_fact_checks": fact_checks,
                "schedule_table_headers": headers,
                "dated_schedule_check_failures": sum(not c["present"] for c in dated_checks),
                "passenger_fact_check_failures": sum(not c["present"] for c in fact_checks),
                "has_market_segment_label": "Marketed segment:" in body,
                "has_unknown_or_unverified_label": any(w in body.lower() for w in ["unknown", "unverified", "unconfirmed"]),
                "has_fare_section": "Cost / tarifa:" in body,
                "has_evidence_distinction": "Identity, geometry, dates, clocks, fares, eligibility and accessibility have separate evidence." in body,
                "screenshot": str(image.relative_to(ROOT / "output")),
                "schedule_detail_screenshot": str(detail.relative_to(ROOT / "output")),
                "screen_shot_review": "pending visual inspection",
            })
            page.close()
        version = browser.version
        browser.close()
    report = {
        "method": "Actual KML description fragments rendered unchanged by headless Chromium, with external requests blocked. The fragments' own styling is preserved, with browser defaults otherwise, at illustrative 480/680 CSS-pixel balloon widths. No repair styling is injected by this audit. This is browser rendering QA, not a Google Earth GUI test or operation confirmation.",
        "research_cutoff": data["metadata"]["cutoff"],
        "kml_sha256": hashlib.sha256(raw).hexdigest(),
        "canonical_sha256": hashlib.sha256(canonical_raw).hexdigest(),
        "browser": "Chromium " + version,
        "case_count": len(rows),
        "preserved_initial_case_count": 7,
        "continuation_case_count": len(CONTINUATION_CASES),
        "cases": rows,
        "horizontal_overflow_case_count": sum(any(m["horizontal_overflow_px"] > 1 for m in r["measurements"]) for r in rows),
        "clipped_text_case_count": sum(any(m["clipped_text_cell_count"] for m in r["measurements"]) for r in rows),
        "dated_schedule_check_failures": sum(r["dated_schedule_check_failures"] for r in rows),
        "passenger_fact_check_failures": sum(r["passenger_fact_check_failures"] for r in rows),
        "limitations": ["Google Earth may apply different fonts and balloon dimensions. This browser audit does not establish native Earth balloon behavior; camera review is recorded separately.", "Screenshots and text checks confirm rendered source facts, not actual operation, live availability or complete passenger information."],
    }
    (audits / "POPUP_RENDERING.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    text = ["# Popup browser rendering audit", "", report["method"], "", "Research cutoff: "+report["research_cutoff"]+". "+str(report["case_count"])+" cases retain the original "+str(report["preserved_initial_case_count"])+" and add "+str(report["continuation_case_count"])+" continuation patterns.", "", "KML SHA256: `" + report["kml_sha256"] + "`.", "", "| Case | Width 480 overflow | Width 680 overflow | Dated-field failures | Passenger-fact failures | Preview |", "| --- | ---: | ---: | ---: | ---: | --- |"]
    for row in rows:
        text.append("| " + row["case"] + " | " + " | ".join(str(m["horizontal_overflow_px"]) + " px" for m in row["measurements"]) + " | " + str(row["dated_schedule_check_failures"]) + " | "+str(row["passenger_fact_check_failures"])+" | [preview](../" + row["screenshot"] + ") |")
    for row in rows:
        failed=[check for check in row["passenger_fact_checks"] if not check["present"]]
        if failed:text += ["", "Failed passenger checks for "+row["case"]+": "+"; ".join(c["field"] for c in failed)+"."]
    text += ["", "Native Google Earth balloon behavior is a separate check. These browser screenshots and camera-only map captures do not establish it.", ""]
    (audits / "POPUP_RENDERING.md").write_text("\n".join(text))
    print(json.dumps({k: report[k] for k in ["kml_sha256", "browser", "case_count", "horizontal_overflow_case_count", "clipped_text_case_count", "dated_schedule_check_failures", "passenger_fact_check_failures"]}, indent=2))
    if any(report[key] for key in ["horizontal_overflow_case_count","clipped_text_case_count","dated_schedule_check_failures","passenger_fact_check_failures"]):
        raise ValueError("Popup rendering QA failed; inspect output/audits/POPUP_RENDERING.json and previews")


if __name__ == "__main__":
    main()
