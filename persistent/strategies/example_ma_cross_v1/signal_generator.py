from __future__ import annotations


def generate_signal(fast_ma: float, slow_ma: float) -> str:
    if fast_ma > slow_ma:
        return "BUY"
    if fast_ma < slow_ma:
        return "SELL"
    return "HOLD"
