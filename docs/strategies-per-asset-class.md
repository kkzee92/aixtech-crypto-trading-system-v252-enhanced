# Trading Strategies by Asset Class (v252 Enhanced)

Strategies consume normalized snapshots including multi-horizon indicators (EMA, Supertrend, ADX, Ichimoku, CCI, Williams %R, MFI), momentum (RSI, StochRSI, MACD), volume (OBV, Force Index, VWAP, BB), anomaly, and regime flags. They produce structured signals with adaptive confluence.

## Bitcoin (BTC)

Conservative multi-horizon trend with high ADX/Ichimoku/CCI/Williams%R/MFI preference and wider ATR-based risk.

## Ethereum (ETH)

Trend + funding rate + ETH/BTC relative strength.

## Major Altcoins

Momentum ranking with liquidity, volume, and relative strength filters.

## Mid/Small Caps

High-volatility breakouts with strict liquidity and higher anomaly sensitivity.

## Stablecoins

Peg deviation and yield monitoring (informational).

## DeFi Tokens

Technical confluence + TVL/on-chain proxies; smaller size due to smart-contract risk.

All signals must pass the deterministic RiskGate before any paper action.
