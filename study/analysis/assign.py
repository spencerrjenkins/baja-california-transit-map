"""Shortest-path-tree flow accumulation (all-or-nothing assignment), numba-accelerated."""
from __future__ import annotations

import numpy as np
from numba import njit
from scipy.sparse.csgraph import dijkstra


@njit(cache=True)
def _accumulate(dist, pred, demand_nodes, demand_vals, n_street, route_line, n_lines,
                board_out, pkm_out, ride_len):
    """For one origin tree: push destination demands up the predecessor tree.
    Records boardings per line (street->route edges), passenger-minutes ridden
    per line, and returns per-node through-flow for street edges."""
    n = dist.shape[0]
    load = np.zeros(n)
    for k in range(demand_nodes.shape[0]):
        d = demand_nodes[k]
        if np.isfinite(dist[d]):
            load[d] += demand_vals[k]
    order = np.argsort(-dist)
    for idx in range(n):
        v = order[idx]
        if not np.isfinite(dist[v]):
            continue
        p = pred[v]
        if p < 0:
            continue
        f = load[v]
        if f == 0.0:
            continue
        load[p] += f
        if v >= n_street and p < n_street:
            board_out[route_line[v - n_street]] += f
        elif v >= n_street and p >= n_street:
            pkm_out[route_line[v - n_street]] += f * ride_len
    return load


def assign(M, n_street, route_node_line, n_lines, origins, od_rows, dest_nodes, spacing_km, limit=150.0, batch=16):
    """M: CSR cost matrix; origins: node per origin zone; od_rows: (n_orig x n_dest)
    flows; dest_nodes: node per destination zone. Returns boardings and
    passenger-km per line, and street-node through-flow (sum over origins)."""
    boards = np.zeros(max(n_lines, 1))
    pkm = np.zeros(max(n_lines, 1))
    node_flow = np.zeros(M.shape[0])
    rl = route_node_line.astype(np.int64) if len(route_node_line) else np.zeros(1, np.int64)
    for i in range(0, len(origins), batch):
        D, P = dijkstra(M, directed=True, indices=origins[i:i + batch], limit=limit, return_predecessors=True)
        for k in range(D.shape[0]):
            row = od_rows[i + k]
            m = row > 0
            load = _accumulate(D[k], P[k].astype(np.int64), dest_nodes[m].astype(np.int64), row[m].astype(np.float64), n_street,
                               rl, n_lines, boards, pkm, spacing_km)
            node_flow += load
    return boards, pkm, node_flow


def common_line_sets(geoms, overlap_share=0.6, buffer_m=150.0, mutual=False, eligible=None):
    """Common-line sets. j is in S_i iff at least overlap_share of line i's
    length lies within buffer_m of line j (j serves i's riders' segment).
    With mutual=True, the condition must also hold with i and j swapped.
    eligible: optional boolean mask; ineligible lines (e.g. restricted
    services excluded from the routing graph) never join another line's set."""
    import shapely
    from shapely.strtree import STRtree
    geoms = list(geoms)
    bufs = [g.buffer(buffer_m) for g in geoms]
    lens = np.array([max(g.length, 1e-9) for g in geoms])
    tree = STRtree(geoms)
    sets = []
    for i, b in enumerate(bufs):
        S = [i]
        for j in tree.query(b):
            if j == i or (eligible is not None and not eligible[j]):
                continue
            i_in_j = shapely.intersection(geoms[i], bufs[j]).length / lens[i]
            if i_in_j < overlap_share:
                continue
            if mutual and shapely.intersection(geoms[j], b).length / lens[j] < overlap_share:
                continue
            S.append(int(j))
        sets.append(S)
    return sets


def common_lines_split(boards, headways, sets):
    """Redistribute each line's all-or-nothing boardings over its common-line
    set in proportion to frequency (Chriqui & Robillard 1975). Conserves total."""
    boards = np.asarray(boards, float)
    f = 1.0 / np.asarray(headways, float)
    out = np.zeros_like(boards)
    for i, S in enumerate(sets):
        if boards[i] == 0:
            continue
        fs = f[S]
        out[S] += boards[i] * fs / fs.sum()
    return out
