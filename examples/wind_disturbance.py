"""
Example: Wind Disturbance Simulation

This example demonstrates how to extend the simulator with environmental disturbances.
Note: This requires modifying the base simulator to include wind effects.
"""

from rocket_soft_landing import (
    RocketParameters,
    PIDController,
    RocketLandingSimulator
)
import numpy as np
import matplotlib.pyplot as plt


def simulate_with_wind(wind_speed=5.0):
    """
    Simulate landing with wind disturbance
    
    Wind creates additional drag force: F_wind = -k * wind_speed * v
    This can be approximated by adding perturbation to thrust
    
    Args:
        wind_speed: Wind speed in m/s
    """
    
    print("\n" + "="*60)
    print(f"WIND DISTURBANCE SIMULATION (Wind: {wind_speed} m/s)")
    print("="*60 + "\n")
    
    # Rocket parameters
    params = RocketParameters(
        m=1000,
        g=9.81,
        T_max=15000,
        z0=1000,
        v0=-50,
        target_velocity=-2.0
    )
    
    # PID controller (needs stronger gains for wind)
    controller = PIDController(
        params,
        Kp=700,    # Increased from 500
        Ki=80,     # Increased from 50
        Kd=1500    # Increased from 1000
    )
    
    # Create simulator
    simulator = RocketLandingSimulator(params, controller)
    
    # Note: This is a conceptual example
    # To actually implement wind, you would need to:
    # 1. Modify the ODE in RocketLandingSimulator.rocket_dynamics()
    # 2. Add: dv/dt = -g + T/m - k_wind * wind_speed * v / m
    # 3. Where k_wind is a drag coefficient (~0.1 to 0.5)
    
    print("⚠️  This is a conceptual example showing how to set up wind simulation")
    print("    Actual implementation requires modifying the ODE system")
    print()
    print("To implement wind disturbance:")
    print("  1. Add wind_speed parameter to RocketParameters")
    print("  2. Modify rocket_dynamics() to include drag term")
    print("  3. Update the derivative calculation:")
    print("     dv/dt = -g + T/m - k_wind * wind * v / m")
    print()
    print("📝 Modified ODE would be:")
    print("   dz/dt = v")
    print("   dv/dt = -g + T/m - k_drag * wind * v / m")
    print()
    
    # Run nominal simulation (without wind)
    print("Running nominal simulation (no wind)...")
    results = simulator.simulate()
    
    print(f"\n✓ Landing Time: {results['landing_time']:.2f} s")
    print(f"✓ Landing Velocity: {results['landing_velocity']:.2f} m/s")
    print(f"✓ Fuel Used: {results['fuel_used']:.0f} N·s")
    print(f"✓ Success: {'YES' if results['success'] else 'NO'}")
    
    # Create visualization
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f'Landing Simulation (Nominal - No Wind)', fontsize=16, fontweight='bold')
    
    # Altitude
    axes[0, 0].plot(results['time'], results['altitude'], 'b-', linewidth=2)
    axes[0, 0].set_xlabel('Time (s)')
    axes[0, 0].set_ylabel('Altitude (m)')
    axes[0, 0].set_title('Altitude Profile')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Velocity
    axes[0, 1].plot(results['time'], results['velocity'], 'r-', linewidth=2)
    axes[0, 1].axhline(y=params.target_velocity, color='g', linestyle='--', label='Target')
    axes[0, 1].set_xlabel('Time (s)')
    axes[0, 1].set_ylabel('Velocity (m/s)')
    axes[0, 1].set_title('Velocity Profile')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Thrust
    axes[1, 0].plot(results['thrust_time'], np.array(results['thrust'])/1000, 'g-', linewidth=2)
    axes[1, 0].set_xlabel('Time (s)')
    axes[1, 0].set_ylabel('Thrust (kN)')
    axes[1, 0].set_title('Thrust Control')
    axes[1, 0].grid(True, alpha=0.3)
    
    # Phase plane
    axes[1, 1].plot(results['altitude'], results['velocity'], 'purple', linewidth=2)
    axes[1, 1].plot(results['altitude'][0], results['velocity'][0], 'go', markersize=10, label='Start')
    axes[1, 1].plot(results['altitude'][-1], results['velocity'][-1], 'ro', markersize=10, label='Landing')
    axes[1, 1].set_xlabel('Altitude (m)')
    axes[1, 1].set_ylabel('Velocity (m/s)')
    axes[1, 1].set_title('Phase Plane (z vs v)')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('wind_disturbance_example.png', dpi=150, bbox_inches='tight')
    print("\n📊 Plot saved as 'wind_disturbance_example.png'")
    plt.show()


def show_wind_implementation_guide():
    """Show how to implement wind in the simulator"""
    
    print("\n" + "="*60)
    print("WIND IMPLEMENTATION GUIDE")
    print("="*60 + "\n")
    
    print("Step 1: Extend RocketParameters")
    print("-" * 60)
    print("""
@dataclass
class RocketParameters:
    m: float
    g: float
    T_max: float
    z0: float
    v0: float
    target_velocity: float
    wind_speed: float = 0.0      # NEW: wind speed in m/s
    k_drag: float = 0.3           # NEW: drag coefficient
""")
    
    print("\nStep 2: Modify rocket_dynamics() method")
    print("-" * 60)
    print("""
def rocket_dynamics(self, t, state):
    z, v = state
    T = self.controller.compute_thrust(z, v, t)
    
    # Add wind drag term
    F_wind = -self.params.k_drag * self.params.wind_speed * v
    
    dz = v
    dv = -self.params.g + T/self.params.m + F_wind/self.params.m
    
    return [dz, dv]
""")
    
    print("\nStep 3: Usage Example")
    print("-" * 60)
    print("""
# Create parameters with wind
params = RocketParameters(
    m=1000,
    g=9.81,
    T_max=15000,
    z0=1000,
    v0=-50,
    target_velocity=-2.0,
    wind_speed=10.0,    # 10 m/s wind
    k_drag=0.3          # drag coefficient
)

# Use stronger PID gains to compensate for wind
controller = PIDController(params, Kp=700, Ki=80, Kd=1500)
simulator = RocketLandingSimulator(params, controller)
results = simulator.simulate()
""")
    
    print("\nPhysics Explanation")
    print("-" * 60)
    print("""
Wind creates a drag force proportional to velocity:
    F_wind = -k_drag * wind_speed * v

This modifies the equation of motion:
    m * dv/dt = -m*g + T + F_wind
    dv/dt = -g + T/m - (k_drag * wind_speed * v) / m

Effect on landing:
  - Wind increases descent velocity (makes landing harder)
  - PID controller must work harder to compensate
  - More fuel is consumed
  - Stronger controller gains (Kp, Ki, Kd) needed
""")


if __name__ == "__main__":
    # Show implementation guide
    show_wind_implementation_guide()
    
    # Run example simulation (nominal, no wind)
    simulate_with_wind(wind_speed=0.0)
    
    print("\n✨ Wind disturbance example complete!")
    print("   To implement actual wind effects, follow the guide above.\n")
