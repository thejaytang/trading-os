from __future__ import annotations

from pathlib import Path

from system.workflows._helpers import (
    leader_packet,
    metadata,
    new_workflow_id,
    root_path,
    write_json,
    write_leader_packet,
    write_text,
)


def run(strategy_id: str = "example_ma_cross_v1", root: str | Path | None = None, workflow_id: str | None = None) -> dict:
    root_dir = root_path(root)
    workflow_id = workflow_id or new_workflow_id("backtest")
    run_dir = root_dir / "workspace" / "active_runs" / workflow_id
    run_dir.mkdir(parents=True, exist_ok=True)
    leader = leader_packet(workflow_id, f"backtest workflow for {strategy_id}", "backtest_workflow")
    leader_packet_path = write_leader_packet(root_dir, run_dir, leader)
    experiment_id = f"exp_{workflow_id}"
    candidate_dir = root_dir / "workspace" / "promotion_queue" / "candidate_experiments" / experiment_id
    candidate_dir.mkdir(parents=True, exist_ok=True)

    write_text(candidate_dir / "experiment.yaml", f"experiment_id: {experiment_id}\nstrategy_id: {strategy_id}\nstatus: backtested_stub\n")
    write_json(candidate_dir / "data_version.json", {"vendor": "Massive", "version": "stub", "workflow_id": workflow_id})
    write_text(candidate_dir / "code_version.txt", "local-stub\n")
    write_json(candidate_dir / "params.json", {"fast_window": 20, "slow_window": 50})
    write_json(candidate_dir / "cost_model.json", {"commission": "stub", "amount": 0})
    write_json(candidate_dir / "slippage_model.json", {"model": "stub", "bps": 0})
    write_json(candidate_dir / "results.json", {"sharpe": 0.0, "max_drawdown": 0.0, "status": "stub"})
    write_text(candidate_dir / "review.md", "Backtest stub completed. No external QuantConnect backtest was run.\n")
    write_json(candidate_dir / "metadata.json", metadata(workflow_id, "backtest_workflow", "QuantConnectAgent"))
    return {
        "workflow_id": workflow_id,
        "experiment_id": experiment_id,
        "candidate_dir": str(candidate_dir),
        "leader_packet": str(leader_packet_path),
        "status": "completed_stub",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2))
