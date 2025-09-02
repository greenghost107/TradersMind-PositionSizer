# TradersMind PositionSizer (Python Version)

A Python Flask web application for calculating position sizing with ATR% volatility adjustments.

## Features

- **ATR% Volatility Integration**: Adjust position sizes based on volatility levels
- **Multiplier Logic**: 
  - ATR% 0-2%: 1.2x multiplier (Low volatility - GREEN)
  - ATR% 2-4%: 1.0x multiplier (Normal volatility - NEUTRAL)
  - ATR% 4-6%: 0.8x multiplier (High volatility - ORANGE)
  - ATR% 6%+: 0.6x multiplier (Extreme volatility - RED)
- **Dual Calculations**: Shows both standard and ATR%-adjusted positions
- **Visual Warnings**: High volatility warnings and risk assessments
- **Dark Theme**: Professional dark UI matching the original design

## Installation

1. Install Python dependencies:
```bash
# Using system packages (if available)
sudo apt install python3-flask python3-flask-cors python3-pydantic

# OR using pip with --break-system-packages (if needed)
pip3 install --break-system-packages flask flask-cors pydantic

# OR create virtual environment (requires python3-venv)
sudo apt install python3-venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Run the application:
```bash
python3 app.py
```

3. Open your browser to `http://localhost:5000`

## Files Structure

- `app.py` - Flask web server with API endpoints
- `models.py` - Pydantic data models for configuration and results
- `calculations.py` - Position sizing logic with ATR adjustments
- `templates/index.html` - Web interface with JavaScript frontend
- `requirements.txt` - Python dependencies
- `config.json` - Persistent configuration storage (auto-created)

## API Endpoints

- `GET /` - Web interface
- `GET /api/config` - Get current configuration
- `PUT /api/config` - Update configuration
- `POST /api/calculate` - Calculate position sizing

## Usage

1. Enter stock price, EMA20 price (stop loss), and breakout price
2. Set ATR% volatility percentage
3. View both standard and ATR%-adjusted position calculations
4. Monitor volatility warnings and risk assessments

The app automatically saves your configuration and provides real-time calculations as you adjust inputs.