from pathlib import Path

from system.workflows.backtest_workflow import run


def test_backtest_creates_experiment_candidate(tmp_path: Path):
    result = run(root=tmp_path, workflow_id="backtest_test")
    candidate = Path(result["candidate_dir"])
    for file_name in ["data_version.json", "code_version.txt", "params.json", "cost_model.json", "slippage_model.json", "results.json"]:
        assert (candidate / file_name).exists()
