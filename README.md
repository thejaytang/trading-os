# Trading OS

![Trading OS system architecture](assets/trading-os-architecture.png)

[![Python](https://img.shields.io/badge/Python-3.10%2B-1f6feb)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/tests-pytest-2da44e)](tests/)
[![Mode](https://img.shields.io/badge/default-paper%20mode-0969da)](config/broker_mode.yaml)
[![Safety](https://img.shields.io/badge/live%20trading-disabled-b42318)](docs/risk_policy.md)

`trading-os` is a Codex-operated multi-agent quantitative trading research and execution system. It is designed to turn market data, research notes, strategy ideas, risk checks, and execution preparation into a controlled workflow with auditable artifacts.

It is not a live trading bot. The current implementation is a local, safety-first scaffold with adapter stubs for **Massive**, **SEC EDGAR**, **FRED**, **QuantConnect**, and **IBKR**.

## What This System Does

- Coordinates 10 specialized agents through **LeaderAgent**.
- Converts research and strategy ideas into structured candidate assets.
- Builds local quick backtest artifacts and **QuantConnect**-oriented code stubs.
- Keeps workflow output in `workspace/` until it is reviewed.
- Promotes only approved long-term assets into `persistent/`.
- Enforces **RiskControlAgent** gates before paper or live-related workflows.
- Rejects natural language orders and accepts only structured **OrderSchema** payloads.
- Keeps **paper mode** as the default and blocks live trading unless every explicit gate is passed.

## Core Agents

| Agent | Responsibility |
| --- | --- |
| **LeaderAgent** | Orchestrates workflows, assigns skills, reviews candidates, and controls promotion. |
| **DataAgent** | Prepares market, news, macro, broker, and reference data packets. |
| **ResearchAgent** | Produces structured facts, interpretations, signals, risk flags, and confidence values. |
| **StrategyAgent** | Ingests external strategy ideas and manages strategy lifecycle assets. |
| **QuantEngineeringAgent** | Generates Python, schemas, local tests, and strategy implementation stubs. |
| **QuantConnectAgent** | Prepares **QuantConnect** project, backtest, object store, and deployment artifacts. |
| **PortfolioCapitalAgent** | Tracks capital views, liquidity, allocation, FX exposure, and sizing guidance. |
| **RiskControlAgent** | Enforces limits, approval gates, broker safety, key-leak checks, and rejection authority. |
| **BrokerExecutionAgent** | Handles paper-safe broker snapshots, structured orders, fills, and execution reports. |
| **ReportingAgent** | Produces daily, weekly, strategy, risk, capital, execution, and decision reports. |

## Workflows

| Workflow | Output |
| --- | --- |
| Daily workflow | Data packet, research packet, risk packet, signal file, and report candidate. |
| Strategy ingestion | Parsed strategy package, metadata, risk file, source, and **QuantConnect** stub. |
| Backtest workflow | Local experiment candidate with params, cost model, slippage model, results, and review. |
| Paper trading preparation | Paper-mode execution preparation with risk and approval gates. |
| Live trading preparation | Disabled by default and blocked unless risk, human, and config gates all pass. |

## Repository Layout

```text
trading-os/
  system/          agents, skills, workflows, schemas, runtime
  config/          policies, risk limits, broker mode, data sources
  workspace/       temporary runs, handoff packets, scratch, promotion queue
  persistent/      promoted long-term assets, organized by asset type
  quantconnect/    QuantConnect-oriented algorithm and model stubs
  integrations/    Massive, SEC EDGAR, FRED, IBKR, QuantConnect adapters
  outputs/         generated signals, reports, orders, exports
  logs/            workflow, risk, broker, promotion, and system logs
  tests/           schema, risk, promotion, workflow, security, integration tests
  docs/            architecture, operating manual, policies, integration notes
```

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
make test
```

Run the local daily workflow:

```bash
make daily
```

Create a strategy ingestion candidate:

```bash
make strategy-ingestion
```

## Configuration

Copy `.env.example` to `.env.local` for local-only settings:

```bash
cp .env.example .env.local
```

Keep real credentials out of Git. The repository ignores `.env`, `.env.*`, broker snapshots, generated orders, runtime logs, and personal capital or ledger files by default.

External API requests are disabled unless explicitly enabled:

```text
EXTERNAL_API_REQUESTS_ENABLED=false
LIVE_TRADING_ENABLED=false
BROKER_MODE=paper
```

## Safety Model

`trading-os` treats execution as a gated workflow, not a chat command.

- **RiskControlAgent** rejection cannot be overridden by **LeaderAgent**.
- Subagents cannot write directly to `persistent/`.
- Promotion requires schema checks, source validation, metadata, policy compliance, and audit logging.
- Live orders require `risk_approved=true`, `human_approved=true`, and explicit live configuration.
- Natural language orders are rejected.
- Real credentials and account snapshots are treated as local-only data.

## Test Coverage

The current tests cover:

- schema validation
- promotion boundaries
- subagent write restrictions
- broker mode defaults
- live approval gates
- natural language order rejection
- workflow output creation
- credential redaction and committed secret checks

Run:

```bash
make test
```

## Roadmap

- Replace adapter stubs with read-only **Massive**, **FRED**, **SEC EDGAR**, **QuantConnect**, and **IBKR** clients.
- Add richer experiment comparison and strategy registry review.
- Expand portfolio construction and capital allocation rules.
- Add reporting templates for daily, weekly, strategy, risk, capital, and execution review.
- Keep live trading behind explicit configuration, human approval, and **RiskControlAgent** gates.

## Disclaimer

This project is for research, automation design, and paper-trading preparation. It does not provide financial advice and does not execute live trades by default. Use it only with credentials, broker access, and capital controls you fully understand.
