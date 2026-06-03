from __future__ import annotations


def run(human_approved: bool = False, risk_approved: bool = False, live_enabled: bool = False, workflow_id: str = "live_stub") -> dict:
    if not live_enabled:
        return {"workflow_id": workflow_id, "status": "rejected", "reason": "broker_mode live_enabled=false"}
    if not risk_approved:
        return {"workflow_id": workflow_id, "status": "rejected", "reason": "risk approval required"}
    if not human_approved:
        return {"workflow_id": workflow_id, "status": "rejected", "reason": "human approval required"}
    return {"workflow_id": workflow_id, "status": "prepared_stub_only", "live_execution": False}
