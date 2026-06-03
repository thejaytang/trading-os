from system.agents import (
    BrokerExecutionAgent,
    DataAgent,
    LeaderAgent,
    PortfolioCapitalAgent,
    QuantConnectAgent,
    QuantEngineeringAgent,
    ReportingAgent,
    ResearchAgent,
    RiskControlAgent,
    StrategyAgent,
)


def test_all_core_agents_exist_and_run():
    agents = [
        LeaderAgent(),
        DataAgent(),
        ResearchAgent(),
        StrategyAgent(),
        QuantEngineeringAgent(),
        QuantConnectAgent(),
        PortfolioCapitalAgent(),
        RiskControlAgent(),
        BrokerExecutionAgent(),
        ReportingAgent(),
    ]
    assert len(agents) == 10
    for agent in agents:
        output = agent.run({"workflow_id": "wf"})
        assert output["metadata"]["workflow_id"] == "wf"
        assert output["agent"] == agent.name
    assert LeaderAgent().can_write_persistent
    assert not DataAgent().can_write_persistent
