<p align="center"><img src="assets/cover.zh-CN.svg" alt="为 Codex 和 Claude Code 提供结构化本地工作区，用于量化研究和模拟交易准备。" width="100%"></p>

<p align="center"><a href="README.md"><img src="assets/lang-en.svg" alt="Read in English" width="132" height="40"></a> <a href="README.zh-CN.md"><img src="assets/lang-zh.svg" alt="切换到简体中文" width="132" height="40"></a></p>

# Trading OS

**为 Codex 和 Claude Code 提供结构化本地工作区，用于量化研究和模拟交易准备。**

[项目使用与维护入口](../README.md) · [报告问题](https://github.com/thejaytang/trading-os/issues)

## 1. 能完成什么

- 用明确 Agent 角色与结构化产物组织研究、策略审查和报告。
- 区分本地试验与明确获准长期保留的产物。

![仓库中的架构图，外部连接仍以正文边界为准](../assets/trading-os-architecture.png)

## 2. 从这里开始

按[快速开始](../README.md#quick-start)操作。项目支持终端流程与 Agent 会话；Agent 操作前应阅读 AGENTS.md。

## 3. 使用场景

以下为说明性场景；只有明确链接的运行产物才代表本次检查结果。

| 输入或请求 | 预期结果 |
|---|---|
| 策略想法 | 候选资料包、本地回测占位结果与审查背景 |
| 研究会话 | 结构化交接与报告候选 |

```mermaid
flowchart TD
  N0["研究或策略输入"]
  N1["结构化 Agent 流程"]
  N2["风控与审批"]
  N3["经审核的本地产物"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
```

## 4. 使用条件与当前边界

Python 3.10+ 研究脚手架。服务适配器及部分回测、券商路径是占位模拟。默认模拟模式；本地测试通过不证明真实连接或交易盈利。选择相关仓库时应依据其记录的范围，不假定相互替代。

## 5. 资料与来源

下面链接指向实现、操作说明或相关项目，便于进一步判断适用性。

- [项目指南](../README.md)
- [风险规则](../docs/risk_policy.md)
- [工具集成平台](https://github.com/thejaytang/quant-team-os)
- [研究脚手架](https://github.com/thejaytang/trading-os)
- [相关研究脚手架](https://github.com/thejaytang/multi-agent-quant-trading-system)
- [人工决策辅助](https://github.com/thejaytang/finance-exploration)

## 6. 许可与维护

仓库尚未在根目录声明统一许可证；本次展示更新没有改变代码、数据或第三方材料的许可。复用前请确认对应材料的授权。

本页为对外介绍。具体操作、约束和维护说明以链接的项目文档为准。展示页更新：2026-09-22。
