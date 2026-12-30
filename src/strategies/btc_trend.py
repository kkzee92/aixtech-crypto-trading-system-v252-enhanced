"""BTC multi-horizon adaptive trend strategy (v252)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class BTCTrendStrategy(BaseStrategy):
    """Conservative multi-factor trend following for Bitcoin."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema20 = market_snapshot.get("ema20", close)
        ema50 = market_snapshot.get("ema50", close)
        ema200 = market_snapshot.get("ema200", close)
        rsi = market_snapshot.get("rsi", 50)
        stoch_rsi = market_snapshot.get("stoch_rsi", 0.5)
        macd_hist = market_snapshot.get("macd_hist", 0)
        adx = market_snapshot.get("adx", 20)
        cci = market_snapshot.get("cci", 0)
        williams_r = market_snapshot.get("williams_r", -50)
        mfi = market_snapshot.get("mfi", 50)
        supertrend = market_snapshot.get("supertrend_bullish", False)
        ichimoku = market_snapshot.get("ichimoku_bullish", False)
        anomaly = market_snapshot.get("anomaly_score", 0)

        # Multi-horizon alignment
        trend_aligned = ema20 > ema50 > ema200 and supertrend and ichimoku
        momentum_ok = 40 < rsi < 75 and 0.3 < stoch_rsi < 0.8 and macd_hist > 0 and 30 < mfi < 70
        strength_ok = adx > 22 and -100 < cci < 150 and williams_r < -20

        confidence = 0.0
        action = "hold"
        size_hint = 0.0
        rationale = "No strong confluence."

        if trend_aligned and momentum_ok and strength_ok and anomaly < 0.2:
            action = "buy"
            confidence = min(0.87, 0.5 + (adx - 20) / 100 + (cci / 200) + (mfi - 50) / 200)
            size_hint = 0.03  # conservative
            rationale = "Multi-horizon trend alignment with ADX/Ichimoku/CCI/Williams%R/MFI confirmation."
        elif rsi > 80 or williams_r > -10 or mfi > 80:
            action = "sell"
            confidence = 0.62
            size_hint = 0.02
            rationale = "Overbought conditions detected."

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {
                "trend_aligned": trend_aligned,
                "adx": adx,
                "cci": cci,
                "williams_r": williams_r,
                "mfi": mfi,
                "version": "v252",
            },
        }
