"""The record tree: every authored record as one leaf of a SHRINCS-style unbalanced hash tree.

Shared by scripts/build_site.py (which writes the leaf list the 3D view draws) and art/scene.py (the Blender scene).

What is taken from the SHRINCS specification, and what is only modelled on it:
  * An unbalanced tree (UXMSS) hangs one one-time key off each step of a single chain, and one tree holds at most
    256 of them. Records fill the leaves in the order they were submitted; leaf 257 starts a second tree.
  * A one-time key is 32 hash chains of 16 values. WOTS+C signs by mapping a message to 32 digits that must add up
    to exactly 240, using the smallest 16-bit counter that achieves it. encode() applies that rule to a record ID.
    It uses plain SHA-256 rather than the specification's keyed, addressed hash, so it is an illustration and not a
    signature.
"""
from __future__ import annotations

import hashlib

TREE_SIZE = 256
CHAINS = 32
DIGIT_MAX = 15
DIGIT_SUM = 240

TYPES = ["finding", "review", "null-result"]
STATES = ["confirmed", "waiting", "not-upheld", "neutral"]
STATE_OF = {
    "accepted": "confirmed", "matched": "confirmed",
    "mismatched": "not-upheld", "refuted": "not-upheld", "rejected": "not-upheld", "duplicate": "not-upheld",
    "not-penalized": "neutral", "not-scored": "neutral", "withdrawn": "neutral", "unknown": "neutral",
}  # anything else (pending, in-review, ...) is still waiting for an outcome


def encode(rid: str) -> tuple[int, str]:
    """Smallest counter whose digest of the ID has 32 hex digits summing to 240, and those digits."""
    seed = hashlib.sha256(rid.encode()).digest()
    for ctr in range(1 << 16):
        h = hashlib.sha256(seed + ctr.to_bytes(2, "big")).digest()[:16].hex()
        if sum(int(c, 16) for c in h) == DIGIT_SUM:
            return ctr, h
    raise ValueError(f"no counter for {rid}")


def leaves(records: list[dict]) -> list[dict]:
    """Records in the order they were submitted, so a leaf keeps its place as later ones are added."""
    out = []
    for i, r in enumerate(sorted(records, key=lambda r: (r["pr"]["number"], r["id"]))):
        ctr, digits = encode(r["id"])
        out.append({
            "index": i, "id": r["id"], "type": r["type"], "status": r["status"],
            "state": STATE_OF.get(r["status"], "waiting"), "title": r["title"] or "", "counter": ctr, "digits": digits,
        })
    return out
