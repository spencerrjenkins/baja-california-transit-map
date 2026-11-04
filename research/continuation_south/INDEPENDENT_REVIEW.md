# Independent normalization review

A separate agent (`/root/northern_service_updates`) performed a read-only comparison on November 3, 2026. The reviewed bundle SHA256 is:

`aa12a0668d3b0d94d6992101d264718e428976e8891c59d45cb451aac1a1221c`

The reviewer found no material logical or foreign-key issue. It compared all 12 retained Costa de Oro source offers with their schedules, quotes and query dates. Departure clocks remain 13:00; requested and returned service dates match; normalized arrival time/date/day offset and duration are null; fare MXN 3,616 matches `total_with_markup`.

The query ledger reconciles 111 requests as 12 positive, 97 empty, one HTTP error and one publisher stop. No request begins after the HTTP 429 request started at 08:10:56.093783 UTC. Source, route, pattern and stop references resolve across the bundle and the separately supplied core procurement sources.

COMUNDER 601's route patch leaves root notes and source IDs intact. Its Friday/Sunday calendars have unknown term boundaries. Both additional ABC approach segments share exact parent-road coordinates. Maximum edges are 559.760/449.782 m; the final 89.498 m of unsupported terminal frontage remains undrawn.

This is an independent **normalization and relationship review**, not independent field observation, confirmation of current operation, source redistribution permission or a claim of complete rural coverage. All source currentness, timing and geography conflicts remain exposed.

A subsequent offline rebuild blocked every private-cache read and reproduced the identical reviewed bundle SHA256. The local validation checkpoint passes 314 assertions.
