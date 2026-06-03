.PHONY: test leader daily strategy-ingestion backtest

test:
	python3 -m pytest

leader:
	python3 -m system.workflows.leader_orchestrated_workflow "$(TASK)"

daily:
	python3 -m system.workflows.daily_workflow

strategy-ingestion:
	python3 -m system.workflows.strategy_ingestion_workflow

backtest:
	python3 -m system.workflows.backtest_workflow
