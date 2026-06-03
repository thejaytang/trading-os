from __future__ import annotations

from system.agents.base_agent import BaseAgent


class LeaderAgent(BaseAgent):
    def __init__(self) -> None:
        super().__init__(
            name="LeaderAgent",
            role="System orchestration and promotion authority",
            skills=['workflow_control', 'subagent_assignment', 'promotion_review'],
            can_write_workspace=True,
            can_write_persistent=True,
            can_execute_live_trade=False,
        )


    def can_promote_to_persistent(self) -> bool:
        return True

