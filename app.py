from flask import Flask, request, jsonify, render_template
from models import AppConfig, CalculationResult
from calculations import calculate_position
import json
import os

app = Flask(__name__)

CONFIG_FILE = 'config.json'

def load_config():
    """Load configuration from file or return defaults"""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                data = json.load(f)
                return AppConfig(**data)
        except:
            pass
    
    # Default configuration
    return AppConfig(
        accountSize=10000,
        marketCondition='Bullish',
        positionRisk=1,
        stockPrice=0,
        ema20Price=0,
        breakoutPrice=0,
        atrPercentage=2.5,
        numberOfPositions=6,
        stopLossType='ema20',
        customStopLoss=0,
        riskRewardRatio=2.0
    )

def save_config(config: AppConfig):
    """Save configuration to file"""
    try:
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config.dict(), f, indent=2)
    except Exception as e:
        print(f"Error saving config: {e}")

@app.route('/')
def index():
    """Serve the main application page"""
    return render_template('index.html')

@app.route('/api/config', methods=['GET'])
def get_config():
    """Get current configuration"""
    config = load_config()
    return jsonify(config.dict())

@app.route('/api/config', methods=['PUT'])
def update_config():
    """Update configuration"""
    try:
        data = request.json
        
        # Validate stop loss selection
        if data.get('stopLossType') == 'custom' and not data.get('customStopLoss'):
            return jsonify({'error': 'Custom stop loss price is required when Custom is selected'}), 400
        
        if data.get('stopLossType') == 'resistance' and not data.get('breakoutPrice'):
            return jsonify({'error': 'Breakout price is required when Resistance-1% is selected'}), 400
        
        config = AppConfig(**data)
        save_config(config)
        return jsonify(config.dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/calculate', methods=['POST'])
def calculate():
    """Calculate position sizing"""
    try:
        data = request.json
        config = AppConfig(**data)
        result = calculate_position(config)
        return jsonify(result.dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)