# Spain 29N General Election — Real-Time Cryptographic Call Log

**Election date:** Sunday, 29 November 2026 (Congress of Deputies — 350 seats, 52 provinces)  
**Mainland polls close:** 20:00 CET (19:00 UTC)  
**Canary Islands close & official count release:** 21:00 CET (20:00 UTC)

---

## Purpose

This repository is a **real-time, tamper-evident public log** of live election-night calls produced by an automated Bayesian forecasting model during Spain's 29N general election.

Every call is published live to this public GitHub repository as it is emitted, creating two independent proofs of timing and integrity:

1. **Cryptographic Hash Chain (`chain.jsonl`):**
   - Line `0` (`genese`) records the SHA-256 hashes of every frozen model file, parameter set (`tau=0.95`, `m=0.9`, `w=0.25`, `alfa_mc=0.5`, `r_plano=120`, `teto=10000`), and election case **committed before any ballots are counted**.
   - Every subsequent record (`chamada`, `rechamada`, `suspensa`) includes `"anterior"` (the SHA-256 hash of the previous line) and `"hash"` (the SHA-256 of the canonical JSON of the current line). Modifying, inserting, deleting, or reordering any entry breaks the chain.
2. **GitHub Server-Side Commit History:**
   - Each wave of calls is committed and pushed to `main` in real time as it happens, anchored by GitHub's public commit log and push timestamps.

---

## Files

| File | Description |
| --- | --- |
| [`CALLS.md`](CALLS.md) | Human-readable live table of all election-night calls with UTC/CET timestamps, confidence lower bounds, and chain hashes |
| [`chain.jsonl`](chain.jsonl) | Raw, unmodified SHA-256 hash-chained log emitted by the frozen model |
| [`verify_chain.py`](verify_chain.py) | Standalone zero-dependency Python verifier (`python3 verify_chain.py`) |

---

## Independent Verification

Anyone can verify the full hash chain locally in one command:

```bash
git clone https://github.com/DanielOuteiro/29N-public.git
cd 29N-public
python3 verify_chain.py
```

And inspect the exact GitHub push timeline via `git log --format="%h %ci %s"` or the GitHub commit history on this repository.
