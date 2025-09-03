import math
from models import AppConfig, CalculationResult

def get_atr_multiplier(atr_percentage: float) -> float:
    """Get position multiplier based on ATR percentage"""
    if atr_percentage <= 2:
        return 1.2
    elif atr_percentage <= 4:
        return 1.0
    elif atr_percentage <= 6:
        return 0.8
    else:
        return 0.6

def get_volatility_level(atr_percentage: float) -> str:
    """Get volatility level based on ATR percentage"""
    if atr_percentage <= 2:
        return 'Low'
    elif atr_percentage <= 4:
        return 'Normal'
    elif atr_percentage <= 6:
        return 'High'
    else:
        return 'Extreme'

def get_stop_loss_price(config: AppConfig) -> float:
    """Get the stop loss price based on user selection"""
    if config.stopLossType == 'ema20':
        return config.ema20Price
    elif config.stopLossType == 'custom':
        return config.customStopLoss
    elif config.stopLossType == 'resistance':
        return config.breakoutPrice * 0.99
    else:
        return config.ema20Price  # fallback

def calculate_position(config: AppConfig) -> CalculationResult:
    """Calculate position sizing with ATR adjustments"""
    
    # Risk limits based on market condition
    risk_limits = {
        'Bullish': 2,
        'Sideways': 1.5,
        'Bearish': 1
    }
    
    max_risk_percentage = min(config.positionRisk, risk_limits[config.marketCondition])
    max_position_value = config.accountSize / config.numberOfPositions
    stop_loss_price = get_stop_loss_price(config)
    risk_per_share = max(0, config.stockPrice - stop_loss_price)
    dollar_risk_amount = (config.accountSize * max_risk_percentage) / 100
    
    # Calculate base shares from risk management
    base_shares = 0
    if risk_per_share > 0:
        base_shares = math.floor(dollar_risk_amount / risk_per_share)
    
    # Apply position value limits to get the STANDARD position first
    standard_position_value = base_shares * config.stockPrice
    standard_exceeds_max = standard_position_value > max_position_value and max_position_value > 0
    final_standard_shares = base_shares
    if standard_exceeds_max:
        final_standard_shares = math.floor(max_position_value / config.stockPrice)
    
    # Now apply ATR adjustment to the LIMITED standard position
    atr_multiplier = get_atr_multiplier(config.atrPercentage)
    volatility_level = get_volatility_level(config.atrPercentage)
    
    # ATR applies to the final standard position (after portfolio limits)
    final_atr_shares = math.floor(final_standard_shares * atr_multiplier)
    
    # For showing what ATR "intended" vs what we could do unlimited
    atr_intended_shares = math.floor(base_shares * atr_multiplier)  # What ATR wanted from unlimited base
    atr_was_limited = standard_exceeds_max  # ATR is affected if standard position was limited
    
    # Final calculations for standard position
    final_standard_position_value = final_standard_shares * config.stockPrice
    final_standard_dollar_risk = final_standard_shares * risk_per_share
    final_standard_risk_percentage = (final_standard_dollar_risk / config.accountSize) * 100 if config.accountSize > 0 else 0
    
    # Final calculations for ATR-adjusted position
    final_atr_position_value = final_atr_shares * config.stockPrice
    
    # ATR position should never exceed limits since it's based on the limited standard position
    # But check just in case of edge cases
    exceeds_max_position = final_atr_position_value > max_position_value
    
    # Risk:Reward calculations
    risk_percentage_buy_to_stop = (risk_per_share / config.stockPrice) * 100 if config.stockPrice > 0 else 0
    target_price = config.stockPrice + (risk_per_share * config.riskRewardRatio)
    expected_gain_percentage = ((target_price - config.stockPrice) / config.stockPrice) * 100 if config.stockPrice > 0 else 0
    
    return CalculationResult(
        sharesToBuy=final_standard_shares,
        totalPositionValue=final_standard_position_value,
        riskPerShare=risk_per_share,
        dollarRiskAmount=final_standard_dollar_risk,
        riskPercentage=final_standard_risk_percentage,
        maxPositionValue=max_position_value,
        exceedsMaxPosition=exceeds_max_position,
        exceedsRiskLimit=final_standard_risk_percentage > 8,
        atrAdjustedShares=final_atr_shares,
        atrAdjustedPositionValue=final_atr_position_value,
        atrMultiplier=atr_multiplier,
        volatilityLevel=volatility_level,
        atrIntendedShares=atr_intended_shares,
        atrWasLimited=atr_was_limited,
        riskPercentage_buyToStop=risk_percentage_buy_to_stop,
        targetPrice=target_price,
        expectedGainPercentage=expected_gain_percentage,
        currentRiskRewardRatio=config.riskRewardRatio
    )