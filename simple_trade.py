import json
import random
from datetime import datetime

print("CrowdWisdomTrading - Crypto Prediction System")
print("Kelly Criterion Risk Management")
print("=" * 50)

def calculate_kelly(win_probability, win_loss_ratio=2.0):
    kelly_pct = win_probability - ((1 - win_probability) / win_loss_ratio)
    position = max(0, min(0.15, kelly_pct * 0.25))
    return position, kelly_pct

assets = {
    "BTC": {"name": "Bitcoin", "price": 68500, "rsi": 45, "volume": 28500000000},
    "ETH": {"name": "Ethereum", "price": 3520, "rsi": 52, "volume": 15200000000}
}

results = []

for symbol, data in assets.items():
    print(f"\nAnalyzing {data['name']}...")
    print(f"  Price: ${data['price']:,.0f}")
    
    if data['rsi'] < 35:
        direction = "UP"
        confidence = random.uniform(0.65, 0.85)
    elif data['rsi'] > 65:
        direction = "DOWN"
        confidence = random.uniform(0.60, 0.80)
    else:
        direction = "NEUTRAL"
        confidence = random.uniform(0.45, 0.55)
    
    position_size, full_kelly = calculate_kelly(confidence)
    
    print(f"  Prediction: {direction}")
    print(f"  Confidence: {confidence:.1%}")
    print(f"  Position Size: {position_size:.1%} of portfolio")
    print(f"  Expected Value: {(confidence * 2.0 - (1 - confidence)):.3f}")
    
    results.append({
        "symbol": symbol,
        "name": data['name'],
        "timestamp": datetime.now().isoformat(),
        "price": data['price'],
        "prediction": direction,
        "confidence": confidence,
        "position_recommendation": position_size,
        "kelly_full": full_kelly,
        "risk_params": {
            "win_loss_ratio": 2.0,
            "kelly_fraction": 0.25,
            "max_position": 0.15
        }
    })

filename = f"signals_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
with open(filename, 'w') as f:
    json.dump(results, f, indent=2)

print(f"\nResults saved to {filename}")
print("\nKelly Formula: f = p - (q/r)")
print("where p = win probability, q = loss probability, r = reward/risk ratio")
