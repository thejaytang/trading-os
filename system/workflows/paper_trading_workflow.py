from __future__ import annotations

from pathlib import Path

from system.workflows._helpers import metadata, new_workflow_id, root_path, write_json


def run(user_confirmed: bool = False, root: str | Path | None = None, workflow_id: str | None = None) -> dict:
    workflow_id = workflow_id or new_workflow_id("paper")
    if not user_confirmed:
        return {"workflow_id": workflow_id, "status": "blocked_for_user_confirmation", "mode": "paper"}
    root_dir = root_path(root)
    payload = {"workflow_id": workflow_id, "mode": "paper", "status": "started_stub", "metadata": metadata(workflow_id, "paper_trading_workflow", "QuantConnectAgent")}
    write_json(root_dir / "outputs" / "paper_trading" / f"{workflow_id}.json", payload)
    return payload
