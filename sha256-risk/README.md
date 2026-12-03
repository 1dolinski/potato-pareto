# SHA-256 break — exposure & migration cost

The need this curve answers: **who gets hurt if SHA-256 is broken by a real cryptanalytic
advance, and where should migration effort go first.**

> **Read this first.** SHA-256 is **not** broken today, and quantum alone does **not**
> break it: Grover's algorithm only halves preimage resistance to ~128 bits, still
> considered safe (SHA-3-256 alike). The algorithms quantum actually breaks are **RSA and
> ECC** (Shor's) — and the migration that fixes those is the same crypto-agility work
> below. So use this curve as *"what is the blast radius of my hash dependency"*, which is
> the useful question whether or not the hash ever falls.

## Axes

- **x = cost to migrate** — engineering effort to move that layer to SHA-3 / SHA-384 /
  BLAKE3 or hash-based PQC.
- **y = payoff** — blast radius retired (how bad it is if you don't).

The frontier therefore reads as **"where to start"**, not "what to fear". Blast-radius and
effort are order-of-magnitude estimates, not measurements.

## Options

| Layer | Fix cost | Blast radius |
|---|---|---|
| **Software supply chain** (Git/npm/OCI) | ~80 h | 9 |
| **TLS / PKI** | ~400 h | 8 |
| Payments & banking | ~800 h | 6 |
| Cloud & HSM vendors | ~2,000 h | 5 |
| **Bitcoin proof-of-work** | ~20,000 h (hard fork) | 10 |
| SHA-256 ASIC hardware | unrecoverable (e-waste) | 8 |

Frontier = **{supply-chain, bitcoin-pow}**.

## Verdict

**Buy** (adopt standardised hashes, don't invent your own) — start with the **software
supply chain**: rehash commits/packages/images to SHA-3/BLAKE3 and turn on signed
provenance. Cheapest fix, widest blast radius retired. Bitcoin-pow is on the frontier by
raw impact alone, but its fix is a contentious global hard fork and its realistic near-term
risk is Shor's on keys, not the hash.

## Refresh

`frontier.json → refresh_sources`: NIST FIPS 205 / IR 8547 (PQC transition), Europol's
"Harvest Now, Decrypt Later" brief, and the CSA enterprise migration research note.
