"""
Example: Custom Parameters - Rocket Landing Simulation

This example shows how to run simulations with custom parameters.
"""

from rocket_soft_landing import (
    RocketParameters,
    PIDController,
    BangBangController,
    RocketLandingSimulator
)
import matplotlib.pyplot as plt


def example_moon_landing():
    """Simulate landing on the Moon (lower gravity)"""
    print("🌙 Moon Landing Simulation")
    print("=" * 50)
    
    # Moon parameters
    params = RocketParameters(
        m=1000,          # mass (kg)
        g=1.62,          # Moon gravity (m/s²)
        T_max=15000,     # max thrust (N)
        z0=1000,         # initial altitude (m)
        v0=-30,          # initial velocity (m/s)
        target_velocity=-1.0  # gentle landing on Moon
    )
    
    # Use PID controller
    controller = PIDController(params, Kp=300, Ki=30, Kd=600)
    
    # Run simulation
    simulator = RocketLandingSimulator(params, controller)
    results = simulator.simulate()
    
    # Print results
    print(f"Landing Time: {results['landing_time']:.2f} s")
    print(f"Landing Velocity: {results['landing_velocity']:.2f} m/s")
    print(f"Fuel Used: {results['fuel_used']:.0f} N·s")
    print(f"Success: {'✓ YES' if results['success'] else '✗ NO'}")
    print()


def example_mars_landing():
    """Simulate landing on Mars"""
    print("🔴 Mars Landing Simulation")
    print("=" * 50)
    
    # Mars parameters
    params = RocketParameters(
        m=1000,
        g=3.71,          # Mars gravity (m/s²)
        T_max=15000,
        z0=1500,
        v0=-40,
        target_velocity=-1.5
    )
    
    controller = PIDController(params, Kp=400, Ki=40, Kd=800)
    simulator = RocketLandingSimulator(params, controller)
    results = simulator.simulate()
    
    print(f"Landing Time: {results['landing_time']:.2f} s")
    print(f"Landing Velocity: {results['landing_velocity']:.2f} m/s")
    print(f"Fuel Used: {results['fuel_used']:.0f} N·s")
    print(f"Success: {'✓ YES' if results['success'] else '✗ NO'}")
    print()


def example_heavy_rocket():
    """Simulate heavy rocket landing on Earth"""
    print("🚀 Heavy Rocket Landing (Earth)")
    print("=" * 50)
    
    # Heavy rocket parameters
    params = RocketParameters(
        m=2000,          # 2 ton rocket
        g=9.81,
        T_max=30000,     # More powerful engine
        z0=1000,
        v0=-50,
        target_velocity=-2.0
    )
    
    controller = PIDController(params, Kp=1000, Ki=100, Kd=2000)
    simulator = RocketLandingSimulator(params, controller)
    results = simulator.simulate()
    
    print(f"Landing Time: {results['landing_time']:.2f} s")
    print(f"Landing Velocity: {results['landing_velocity']:.2f} m/s")
    print(f"Fuel Used: {results['fuel_used']:.0f} N·s")
    print(f"Success: {'✓ YES' if results['success'] else '✗ NO'}")
    print()


def example_high_altitude():
    """Simulate landing from very high altitude"""
    print("🏔️ High Altitude Landing")
    print("=" * 50)
    
    params = RocketParameters(
        m=1000,
        g=9.81,
        T_max=15000,
        z0=5000,         # 5 km altitude!
        v0=-80,          # Fast descent
        target_velocity=-2.0
    )
    
    controller = PIDController(params, Kp=500, Ki=50, Kd=1000)
    simulator = RocketLandingSimulator(params, controller)
    results = simulator.simulate()
    
    print(f"Landing Time: {results['landing_time']:.2f} s")
    print(f"Landing Velocity: {results['landing_velocity']:.2f} m/s")
    print(f"Fuel Used: {results['fuel_used']:.0f} N·s")
    print(f"Success: {'✓ YES' if results['success'] else '✗ NO'}")
    print()


if __name__ == "__main__":
    print("\n")
    print("╔════════════════════════════════════════════════╗")
    print("║    CUSTOM PARAMETERS - EXAMPLE SCENARIOS       ║")
    print("╚════════════════════════════════════════════════╝")
    print("\n")
    
    example_moon_landing()
    example_mars_landing()
    example_heavy_rocket()
    example_high_altitude()
    
    print("\n✨ All scenarios complete!")
    print("Try modifying the parameters above to experiment further.\n")
