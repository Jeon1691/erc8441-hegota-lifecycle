#!/usr/bin/env python3
"""Offline summary of txpool/responses.jsonl and txpool/txpool_results.csv. Reads files only, no network."""
import csv, json, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def walk(node, out):
    """Collect (upstream name, innermost message) pairs from the proxy error tree."""
    if isinstance(node, list):
        for n in node:
            walk(n, out)
        return
    if not isinstance(node, dict):
        return
    det = node.get("details")
    up = det.get("upstreamId") if isinstance(det, dict) else None
    if up:
        m = re.search(r"rpc-(.+?)-\d+\.srv", up)
        name = m.group(1) if m else up
        cur = node
        while isinstance(cur.get("cause"), dict):
            cur = cur["cause"]
        msg = cur.get("message", "")
        dd = cur.get("details")
        if isinstance(dd, dict) and isinstance(dd.get("data"), str):
            msg += " [" + dd["data"] + "]"
        out.append((name, msg))
    for v in node.values():
        if isinstance(v, (dict, list)):
            walk(v, out)

def client_of(name):
    if name == "bootnode":
        return "geth"
    c = name.split("-")[-1]
    return {"nimbusel": "nimbus-eth1"}.get(c, c)

rows = [json.loads(l) for l in open(os.path.join(ROOT, "txpool", "responses.jsonl"))]
csvrows = list(csv.DictReader(open(os.path.join(ROOT, "txpool", "txpool_results.csv"))))

print("sends:", len(rows), " csv rows:", len(csvrows))
by_prefix = collections.defaultdict(list)
for r in rows:
    by_prefix[r["prefix"]].append(r)

for p in sorted(by_prefix):
    rs = by_prefix[p]
    rejected = sum(1 for r in rs if "result" not in r["resp"])
    hashed = [r["case"] for r in rs if "result" in r["resp"]]
    included = sum(1 for c in csvrows if int(c["prefix_budget"]) == p and c["included"] == "yes")
    print(f"\nprefix budget {p}: sends {len(rs)}, rejected by the proxy {rejected}, hash returned {hashed or 'none'}, included on chain {included}")
    per = collections.defaultdict(collections.Counter)
    ups = collections.defaultdict(set)
    top_only = 0
    for r in rs:
        x = r["resp"]
        if "result" in x:
            continue
        j = json.loads(x["body"]) if "body" in x else x
        pairs = []
        walk(j.get("error", {}), pairs)
        if not pairs:
            top_only += 1
            per["(proxy top level only)"][j.get("error", {}).get("message", "")[:100]] += 1
            continue
        seen = {}
        for name, msg in pairs:
            seen.setdefault(client_of(name), msg)
            ups[client_of(name)].add(name)
        for cl, msg in seen.items():
            per[cl][msg[:100]] += 1
    for cl in sorted(per):
        print(f"  {cl}: " + "; ".join(f"{v} x {k}" for k, v in per[cl].items()))
    if ups:
        print("  upstream node names per client:", {k: len(v) for k, v in sorted(ups.items())})
