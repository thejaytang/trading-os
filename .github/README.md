<p align="center"><img src="assets/cover.svg" alt="Give Codex and Claude Code a structured local workspace for quantitative research and paper-trading preparation." width="100%"></p>

<p align="center"><a href="README.md"><img src="assets/lang-en.svg" alt="Read in English" width="132" height="40"></a> <a href="README.zh-CN.md"><img src="assets/lang-zh.svg" alt="切换到简体中文" width="132" height="40"></a></p>

# Trading OS

**Give Codex and Claude Code a structured local workspace for quantitative research and paper-trading preparation.**

[Project usage and maintenance](../README.md) · [Report an issue](https://github.com/thejaytang/trading-os/issues)

## 1. What you can do

- Use named agent roles and structured artifacts for research, strategy review and reporting.
- Keep local experiments separate from assets explicitly approved for long-term use.

![Repository architecture diagram; integration limits remain as stated below](../assets/trading-os-architecture.png)

## 2. Start here

Follow the [quick start](../README.md#quick-start). The project supports terminal workflows as well as agent sessions; read AGENTS.md before an agent operates it.

## 3. Use cases

These are illustrative scenarios. Only explicitly linked execution artifacts represent checks performed for this update.

| Input or request | Expected result |
|---|---|
| A strategy idea | A candidate package, local backtest stub and review context |
| A research session | Structured handoffs and a report candidate |

```mermaid
flowchart TD
  N0["Research or strategy input"]
  N1["Structured agent workflow"]
  N2["Risk and approval gates"]
  N3["Reviewed local artifacts"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
```

## 4. Requirements and current limits

Python 3.10+ research scaffold. Provider adapters and several backtest/broker paths are stubs. Paper mode is the default; real connectivity and profitable trading are not established by running local tests. Choose related repositories by their documented scope rather than assuming one replaces another.

## 5. Documentation and sources

These links identify the implementation, operating instructions or related projects for a closer fit check.

- [Project guide](../README.md)
- [Risk policy](../docs/risk_policy.md)
- [Tool-oriented platform](https://github.com/thejaytang/quant-team-os)
- [Research scaffold](https://github.com/thejaytang/trading-os)
- [Related scaffold](https://github.com/thejaytang/multi-agent-quant-trading-system)
- [Manual decision support](https://github.com/thejaytang/finance-exploration)

## 6. License and maintenance

No repository-wide license is declared at the root. This presentation update does not change the terms of code, data or third-party material; confirm permission for the material you want to reuse.

This is the public introduction. Linked project documents remain authoritative for operation, constraints and maintenance. Presentation updated: 2026-09-22.

<!-- storage-location -->
---

Storage: materials for this project that are not code (data, documents, large files), if any, are kept in the owner's Google Drive at `归档/quant/trading-os/`.
