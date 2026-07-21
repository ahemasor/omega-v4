"""Per-deployment model profile for this miner.

Committed and included in the published implementation hash so the model
identity is verifiable against the repo at the declared commit. Kept in sync
with the trained artifact's metadata (a bounded regressor distilled from the
reference heuristic scorer).
"""

MODEL_PROFILE = {
    "model_name": "poker44_handguard",
    "model_version": "2",
    "framework": "hgb-distilled-heuristic-v2",
    "build_id": "handguard-d2-20260724",
}
