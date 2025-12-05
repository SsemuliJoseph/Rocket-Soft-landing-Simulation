# ⚡ Quick Start Guide - Rocket Landing Simulator

**Get up and running in 5 minutes!**

---

## 🎯 Choose Your Interface

### 1️⃣ Web GUI (Easiest - No Installation)

**Double-click** `rocket_landing_web_gui.html`

OR

**Open in browser:**
```bash
# Windows PowerShell
Start-Process rocket_landing_web_gui.html

# macOS/Linux
open rocket_landing_web_gui.html
```

✅ **Done!** The simulator opens in your browser.

---

### 2️⃣ Python GUI (Most Powerful)

**Install dependencies:**
```bash
pip install numpy scipy matplotlib
```

**Run:**
```bash
python rocket_landing_gui.py
```

✅ **GUI launches** with interactive controls.

---

### 3️⃣ Command Line (Batch Processing)

**Install dependencies:**
```bash
pip install numpy scipy matplotlib
```

**Run comparison:**
```bash
python rocket_soft_landing.py
```

✅ **Plots saved** as `rocket_landing_comparison.png`

---

## 🎮 Basic Controls

### Parameters to Adjust

**Rocket:**
- **Mass** (kg): 500-2000
- **Gravity** (m/s²): 1-20 (Earth=9.81, Moon=1.62)
- **Max Thrust** (N): 5000-30000
- **Initial Altitude** (m): 100-2000
- **Initial Velocity** (m/s): -100 to -10

**Controllers:**
- **Bang-Bang Threshold**: -30 to -2 m/s
- **PID Gains**: Kp (0-2000), Ki (0-200), Kd (0-3000)

---

## 🚀 First Simulation

**Steps:**
1. Select **PID** controller
2. Set altitude: **1000 m**
3. Set velocity: **-50 m/s**
4. Click **"▶ RUN SIMULATION"**
5. Watch the rocket land!

**Expected Result:**
- Landing time: ~30-40 seconds
- Landing velocity: ~-2 m/s
- Success: ✓ YES

---

## 🎓 Learning Path

### Beginner (30 minutes)
1. Run default simulation
2. Try both controllers (Bang-Bang & PID)
3. Adjust altitude (500m, 1000m, 1500m)
4. Observe landing velocity changes

### Intermediate (2 hours)
1. Tune PID gains (start with Kp)
2. Experiment with different gravity (Moon: 1.62)
3. Try extreme conditions (2000m, -100 m/s)
4. Read theory section in README

### Advanced (1 day)
1. Read DIFFERENTIAL_EQUATIONS_COMPLETE_GUIDE.md
2. Modify code to add features
3. Implement custom controller
4. Compare with real SpaceX data

---

## 📊 Understanding Results

### Success Criteria
- ✅ **|z| < 1m** - Lands on ground
- ✅ **|v| < 5 m/s** - Soft landing

### Quality Ratings
- ⭐⭐⭐ **Excellent**: |v| < 2 m/s
- ⭐⭐ **Good**: 2 ≤ |v| < 4 m/s
- ⭐ **OK**: 4 ≤ |v| < 5 m/s
- ✗ **Failed**: |v| ≥ 5 m/s

---

## 🔧 Troubleshooting

**Problem: Simulation crashes**
→ Check T_max > m*g (must be able to hover)

**Problem: Landing too hard**
→ Increase PID gains (Kp, Ki, Kd)
→ Or make Bang-Bang threshold less negative

**Problem: Using too much fuel**
→ Decrease PID gains
→ Or make Bang-Bang threshold more negative

**Problem: Python GUI won't launch**
→ Install: `pip install numpy scipy matplotlib`

**Problem: Web GUI not working**
→ Use modern browser (Chrome, Firefox, Edge)
→ Enable JavaScript

---

## 📚 Next Steps

1. **Experiment** with parameters
2. **Read** README.md for theory
3. **Study** DIFFERENTIAL_EQUATIONS_COMPLETE_GUIDE.md
4. **Modify** code to add features
5. **Share** your results!

---

## 🎯 Quick Tips

💡 **Start with PID** - smoother landings
💡 **Moon gravity (1.62)** - easier to land
💡 **High thrust** - more control authority
💡 **Small steps** - use dt=0.01 for accuracy
💡 **Experiment** - break things, learn!

---

**Ready to land some rockets? Let's go! 🚀**
