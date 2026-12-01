from typing import Iterable

def expectancy_per_trade(win_rate: float, avg_win: float, avg_loss: float) -> float:
    if not 0.0 <= win_rate <= 1.0:
        raise ValueError("win_rate must be between 0.0 and 1.0")
    if avg_win < 0 or avg_loss < 0:
        raise ValueError("avg_win and avg_loss must be non-negative")
    return (win_rate * avg_win) - ((1.0 - win_rate) * avg_loss)

def payoff_ratio(avg_win: float, avg_loss: float) -> float:
    if avg_loss <= 0:
        raise ValueError("avg_loss must be greater than 0")
    return avg_win / avg_loss

def drawdown_series(equity_curve: Iterable[float]) -> list[dict[str, float]]:
    curve = list(equity_curve)
    if not curve:
        raise ValueError("equity_curve cannot be empty")
    peak = curve[0]
    results = []
    for equity in curve:
        if equity > peak:
            peak = equity
        dd_abs = equity - peak
        dd_pct = (dd_abs / peak) * 100.0 if peak > 0 else 0.0
        results.append({"equity": round(equity, 2), "peak": round(peak, 2), "dd_abs": round(dd_abs, 2), "dd_pct": round(dd_pct, 2)})
    return results

def max_drawdown_pct(equity_curve: Iterable[float]) -> float:
    return min(row["dd_pct"] for row in drawdown_series(equity_curve))

if __name__ == "__main__":
    p_win, win_amt, loss_amt = 0.45, 180.0, 100.0
    sample_equity = [1000, 1180, 1080, 980, 1160, 1340, 1140, 940, 1120, 1300]
    print(f"Payoff ratio: {payoff_ratio(win_amt, loss_amt):.2f}R")
    print(f"Expectancy per trade: ${expectancy_per_trade(p_win, win_amt, loss_amt):.2f}")
    print(f"Max drawdown: {max_drawdown_pct(sample_equity):.2f}%")
