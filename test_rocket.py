"""
Quick Test Script for Rocket Landing Simulation
Verifies all dependencies and runs a single test case
"""

print("="*60)
print("ROCKET LANDING SIMULATION - QUICK TEST")
print("="*60)

# Test 1: Import checks
print("\n1. Checking dependencies...")
try:
    import numpy as np
    print("   ✓ NumPy imported successfully")
except ImportError:
    print("   ✗ NumPy not found. Install: pip install numpy")
    exit(1)

try:
    from scipy.integrate import solve_ivp
    print("   ✓ SciPy imported successfully")
except ImportError:
    print("   ✗ SciPy not found. Install: pip install scipy")
    exit(1)

try:
    import matplotlib.pyplot as plt
    print("   ✓ Matplotlib imported successfully")
except ImportError:
    print("   ✗ Matplotlib not found. Install: pip install matplotlib")
    exit(1)

print("\n2. All dependencies satisfied ✓")

# Test 2: Simple simulation
print("\n3. Running simple test simulation...")

# Simple rocket physics
def rocket_dynamics(t, state):
    z, v = state
    g = 9.81
    m = 1000.0
    T = 12000.0  # Constant thrust
    a = -g + T/m
    return [v, a]

# Landing event
def landing(t, state):
    return state[0]

landing.terminal = True
landing.direction = -1

# Simulate
result = solve_ivp(
    rocket_dynamics,
    t_span=(0, 50),
    y0=[1000, -50],
    events=landing,
    method='RK45'
)

if result.t_events[0].size > 0:
    landing_time = result.t_events[0][0]
    landing_v = result.y_events[0][0][1]
    print(f"   ✓ Simulation completed")
    print(f"   Landing time: {landing_time:.2f} s")
    print(f"   Landing velocity: {landing_v:.2f} m/s")
else:
    print("   ✗ No landing detected")

print("\n" + "="*60)
print("TEST COMPLETE ✓")
print("="*60)
print("\nYou can now run the full simulation:")
print("   python rocket_soft_landing.py")
print("="*60)
