# Rocket Landing Simulator - Examples

This folder contains example scripts demonstrating various features and use cases of the rocket landing simulator.

## 📁 Available Examples

### 1. `custom_parameters.py`
**Demonstrates:** Different planetary scenarios and rocket configurations

Examples included:
- 🌙 **Moon Landing** - Low gravity (1.62 m/s²)
- 🔴 **Mars Landing** - Medium gravity (3.71 m/s²)
- 🚀 **Heavy Rocket** - High mass (2000 kg)
- ⛰️ **High Altitude** - Extreme initial height (5000 m)

**Run:**
```bash
python examples/custom_parameters.py
```

### 2. `compare_controllers.py`
**Demonstrates:** Side-by-side comparison of Bang-Bang vs PID controllers

Features:
- ⚖️ Performance metrics comparison
- 📊 Visual plots (altitude, velocity, thrust)
- 🏆 Automatic "winner" determination
- 📈 Bar chart comparisons

**Run:**
```bash
python examples/compare_controllers.py
```

**Output:**
- Terminal comparison table
- `controller_comparison.png` - 4-panel comparison plot

### 3. `wind_disturbance.py`
**Demonstrates:** How to extend the simulator with environmental effects

Features:
- 💨 Conceptual wind disturbance model
- 📖 Implementation guide
- 🔧 Code modification examples
- 📐 Physics equations explained

**Run:**
```bash
python examples/wind_disturbance.py
```

**Note:** This is a guide/template. Actual wind implementation requires modifying the core simulator.

---

## 🚀 Quick Start

### Run All Examples
```bash
# Custom parameters (Moon, Mars, Heavy, High-altitude)
python examples/custom_parameters.py

# Controller comparison (Bang-Bang vs PID)
python examples/compare_controllers.py

# Wind disturbance guide
python examples/wind_disturbance.py
```

### Run Specific Example
```bash
# From project root
python examples/custom_parameters.py

# Or from examples folder
cd examples
python custom_parameters.py
```

---

## 📚 Learning Path

**Beginner:**
1. Start with `custom_parameters.py` - See how parameters affect landing
2. Experiment with different values (mass, gravity, altitude)

**Intermediate:**
3. Run `compare_controllers.py` - Understand controller differences
4. Modify PID gains (Kp, Ki, Kd) and observe effects

**Advanced:**
5. Study `wind_disturbance.py` - Learn to extend the simulator
6. Implement your own environmental effects

---

## 🎯 Example Output

### Custom Parameters
```
MOON LANDING (g = 1.62 m/s²)
============================
Landing Time: 45.23 s
Landing Velocity: -1.98 m/s
Fuel Used: 12567 N·s
Success: ✓ YES
```

### Controller Comparison
```
COMPARISON
------------------------------------------------------------
Metric                    Bang-Bang       PID             Winner
------------------------------------------------------------
Landing Velocity (m/s)    2.15            1.89            PID
Landing Time (s)          8.45            9.23            Bang-Bang
Fuel Used (N·s)           65432           58901           PID
```

---

## 🔧 Customization Guide

### Modify Parameters
```python
from rocket_soft_landing import RocketParameters

# Create custom scenario
params = RocketParameters(
    m=1500,           # Mass (kg)
    g=9.81,           # Gravity (m/s²)
    T_max=20000,      # Max thrust (N)
    z0=2000,          # Initial altitude (m)
    v0=-60,           # Initial velocity (m/s)
    target_velocity=-2.0  # Target landing velocity (m/s)
)
```

### Tune PID Controller
```python
from rocket_soft_landing import PIDController

# Create controller with custom gains
controller = PIDController(
    params,
    Kp=600,    # Proportional gain (higher = more aggressive)
    Ki=60,     # Integral gain (higher = faster steady-state)
    Kd=1200    # Derivative gain (higher = more damping)
)
```

### Create Bang-Bang Controller
```python
from rocket_soft_landing import BangBangController

# Create binary on/off controller
controller = BangBangController(
    params,
    threshold=-10  # Switch threshold (m/s)
)
```

---

## 📊 Understanding Results

### Success Criteria
- ✅ **Success:** Landing velocity within ±0.5 m/s of target
- ❌ **Crash:** Landing velocity more than 0.5 m/s too fast
- ❌ **Too Slow:** Landing velocity more than 0.5 m/s too slow

### Performance Metrics
- **Landing Time:** Total duration of descent (lower is faster)
- **Landing Velocity:** Final impact velocity (closer to target is better)
- **Fuel Used:** Total thrust integrated over time (lower is more efficient)

### Controller Comparison
- **Bang-Bang:** Fast, fuel-efficient, but rough landing
- **PID:** Smooth, precise, but uses more fuel

---

## 🌍 Planetary Parameters

| Planet  | Gravity (m/s²) | Notes                          |
|---------|----------------|--------------------------------|
| Earth   | 9.81           | Standard reference             |
| Moon    | 1.62           | ~1/6 of Earth                  |
| Mars    | 3.71           | ~3/8 of Earth                  |
| Jupiter | 24.79          | 2.5× Earth (crushing!)         |
| Venus   | 8.87           | Similar to Earth               |

---

## 🧪 Experiment Ideas

### Scenario 1: Gravity Comparison
Run simulations on different planets and compare fuel usage.

### Scenario 2: PID Tuning
Try different Kp, Ki, Kd values:
- High Kp: Fast response, but oscillations
- High Ki: Eliminates steady-state error
- High Kd: Reduces overshoot, adds damping

### Scenario 3: Extreme Conditions
Test edge cases:
- Very high altitude (10,000 m)
- Very fast initial velocity (-100 m/s)
- Heavy rocket (5000 kg)
- Low thrust (T_max = 10000 N)

---

## 📖 Further Reading

- `README.md` - Complete project documentation
- `DIFFERENTIAL_EQUATIONS_COMPLETE_GUIDE.md` - Mathematical derivations
- `QUICK_START.md` - Getting started guide
- `GETTING_STARTED.md` - 5-minute tutorial

---

## 🆘 Troubleshooting

### Import Error
```
ModuleNotFoundError: No module named 'rocket_soft_landing'
```
**Solution:** Run from project root, not from examples/ folder
```bash
cd ..  # Go back to project root
python examples/custom_parameters.py
```

### Missing Dependencies
```
ModuleNotFoundError: No module named 'numpy'
```
**Solution:** Install requirements
```bash
pip install -r requirements.txt
```

### Poor Landing Performance
**Solution:** Tune PID gains
- Landing too fast → Increase Kp
- Oscillations → Increase Kd
- Doesn't reach target → Increase Ki

---

## 💡 Tips

1. **Start Simple** - Use default parameters first
2. **Change One Thing** - Modify one parameter at a time
3. **Compare Results** - Use compare_controllers.py to see differences
4. **Visualize** - Always look at the plots (altitude, velocity, thrust)
5. **Experiment** - Try extreme values to understand limits

---

## 🤝 Contributing

Have a cool example? Add it here!

1. Create new Python file in `examples/`
2. Follow the existing structure
3. Add documentation at the top
4. Update this README

---

## 📧 Questions?

See the main `README.md` for:
- Complete physics equations
- Controller explanations
- Numerical methods
- Theory background

---

**Happy Landing! 🚀✨**
