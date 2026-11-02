#!/usr/bin/env python3
"""Report actual unique searches and retained retry attempts, not bus runtimes."""
import datetime,json,statistics
from pathlib import Path
P=Path(__file__).resolve().parents[1];B=json.load(open(P/'bundle.json'));out={}
for name,prefix,retryfile in [('reservamos','ei_query_','seller_query_retries.json'),('tap_odm','ei_tap_query_','tap_query_retries.json'),('clickbus','ei_clickbus_query_',None)]:
 rs=[r for r in B['booking_queries'] if r['id'].startswith(prefix)];attempts=[dict(r) for r in rs];retry=json.load(open(P/retryfile)) if retryfile and (P/retryfile).exists() else []
 # New normalized query rows contain each retry's latest response; failed prior
 # attempts are counted once here and remain available in sanitized retry index.
 attempts += [r['failed_attempt'] for r in retry];starts=[datetime.datetime.fromisoformat(r['request_start_utc']) for r in attempts];ends=[datetime.datetime.fromisoformat(r['request_end_utc']) for r in attempts];dur=[(e-s).total_seconds() for s,e in zip(starts,ends)]
 out[name]=dict(unique_query_parameter_sets=len(rs),actual_attempts_including_retained_failures=len(attempts),retried_queries=len(retry),first_request_utc=min(starts).isoformat(),last_response_utc=max(ends).isoformat(),collection_span_seconds_including_pauses=round((max(ends)-min(starts)).total_seconds(),3),sum_request_elapsed_seconds_concurrent_not_wall_time=round(sum(dur),3),median_attempt_elapsed_seconds=round(statistics.median(dur),3),max_attempt_elapsed_seconds=round(max(dur),3),dates=sorted({r['service_date'] for r in rs}))
out['limits']=dict(reservamos_request_timeout_seconds=40,reservamos_result_poll_attempts=3,reservamos_initial_workers=3,reservamos_delayed_retry_workers=1,reservamos_retry_spacing_seconds=2,tap_request_timeout_seconds=35,tap_initial_workers=2,tap_retry_workers=3,clickbus_request_timeout_seconds=45,clickbus_workers=2,meaning='Elapsed times measure anonymous query collection, not bus running times. Collection spans include research pauses. An API search can require more than one HTTP call. Snapshot dates do not imply recurring operations. Retry stops if publisher still asks Retry later.')
(P/'collection_metrics.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps(out,ensure_ascii=False,indent=2))
