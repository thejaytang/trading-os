from __future__ import annotations

from pathlib import Path

from system.workflows._helpers import metadata, new_workflow_id, root_path, write_json


def run(root: str | Path | None = None, workflow_id: str | None = None) -> dict:
    root_dir = root_path(root)
    workflow_id = workflow_id or new_workflow_id("capital")
    snapshot = {
        "snapshot_id": workflow_id,
        "total_net_worth": 0,
        "base_currency": "NOK",
        "buckets": {},
        "accounts": [],
        "metadata": metadata(workflow_id, "capital_review_workflow", "PortfolioCapitalAgent"),
    }
    path = root_dir / "workspace" / "promotion_queue" / "candidate_capital_updates" / f"{workflow_id}.json"
    write_json(path, snapshot)
    return {"workflow_id": workflow_id, "capital_candidate": str(path), "status": "completed_stub"}
