from pydantic import BaseModel
from typing import Literal

class AppConfig(BaseModel):
    accountSize: float
    marketCondition: Literal['Bullish', 'Sideways', 'Bearish']
    positionRisk: float
    stockPrice: float
    ema20Price: float
    breakoutPrice: float
    atrPercentage: float
    numberOfPositions: int
    stopLossType: Literal['ema20', 'custom', 'resistance']
    customStopLoss: float
    riskRewardRatio: float  # Reward ratio (e.g., 2.0 for 1:2)

class CalculationResult(BaseModel):
    sharesToBuy: int
    totalPositionValue: float
    riskPerShare: float
    dollarRiskAmount: float
    riskPercentage: float
    maxPositionValue: float
    exceedsMaxPosition: bool
    exceedsRiskLimit: bool
    atrAdjustedShares: int
    atrAdjustedPositionValue: float
    atrMultiplier: float
    volatilityLevel: Literal['Low', 'Normal', 'High', 'Extreme']
    # Additional fields for showing intended vs actual ATR impact
    atrIntendedShares: int  # What ATR calculation wanted before limits
    atrWasLimited: bool     # Whether ATR position was capped by limits
    # Risk:Reward analysis fields
    riskPercentage_buyToStop: float  # (Buy Price - Stop Loss) / Buy Price * 100
    targetPrice: float               # Buy Price + (Risk Per Share * R:R Ratio)
    expectedGainPercentage: float    # (Target Price - Buy Price) / Buy Price * 100
    currentRiskRewardRatio: float    # The R:R ratio used (e.g., 2.0 for 1:2)