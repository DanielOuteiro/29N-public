#!/usr/bin/env python3
"""Zero-dependency cryptographic verifier for chain.jsonl.

Checks:
  1. Line 0 is a valid `genese` block with anterior == "".
  2. Every line's `n` increments strictly by 1.
  3. Every line's `anterior` equals the previous line's `hash`.
  4. Every line's `hash` equals SHA-256 of its canonical JSON (sort_keys=True, compact, UTF-8).
  5. Timestamps are monotonically non-decreasing.
"""
import hashlib
import json
import sys


def verify(path="chain.jsonl"):
    prev_hash = ""
    prev_t = ""
    count = 0
    calls = 0
    suspensas = 0
    genese_t = None
    genese_hash = None

    with open(path, "r", encoding="utf-8") as f:
        for idx, raw in enumerate(f):
            raw = raw.strip()
            if not raw:
                continue
            row = json.loads(raw)
            n = row.get("n")
            if n != idx:
                raise SystemExit(f"FAIL at line {idx}: expected n={idx}, got n={n}")
            ant = row.get("anterior")
            if ant != prev_hash:
                raise SystemExit(f"FAIL at line {idx}: anterior mismatch ({ant} != {prev_hash})")
            want = row.pop("hash", None)
            canon = json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
            got = hashlib.sha256(canon).hexdigest()
            if got != want:
                raise SystemExit(f"FAIL at line {idx}: hash mismatch ({got} != {want})")
            t = str(row.get("t") or "")
            if prev_t and t < prev_t:
                raise SystemExit(f"FAIL at line {idx}: timestamp went backwards ({t} < {prev_t})")
            if idx == 0:
                if row.get("tipo") != "genese":
                    raise SystemExit(f"FAIL: line 0 tipo must be 'genese', got {row.get('tipo')}")
                genese_t = t
                genese_hash = got
            elif row.get("tipo") in ("chamada", "rechamada"):
                calls += 1
            elif row.get("tipo") == "suspensa":
                suspensas += 1
            prev_hash = got
            prev_t = t
            count += 1

    if count == 0:
        print("OK: chain.jsonl is empty (pre-election — waiting for genese)")
        return
    print(f"VERIFIED OK: {count} chained records intact")
    print(f"  Genese time : {genese_t}")
    print(f"  Genese hash : {genese_hash}")
    print(f"  Head hash   : {prev_hash}")
    print(f"  Calls       : {calls} | Suspensas: {suspensas}")


if __name__ == "__main__":
    verify(sys.argv[1] if len(sys.argv) > 1 else "chain.jsonl")
