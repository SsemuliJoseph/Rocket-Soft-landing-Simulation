"""
Example: Compare Controllers - Bang-Bang vs PID

This example runs both controllers and compares their performance.
"""

from rocket_soft_landing import (
    RocketParameters,
    PIDController,
    BangBangController,
    RocketLandingSimulator
)
import matplotlib.pyplot as plt
import numpy as np


def compare_controllers():
    """Compare Bang-Bang and PID controllers"""
    
    # Common parameters
    params = RocketParameters(
        m=1000,
        g=9.81,
        T_max=15000,
        z0=1000,
        v0=-50,
        target_velocity=-2.0
    )
    
    print("\n" + "="*60)
    print("CONTROLLER COMPARISON")
    print("="*60 + "\n")
    
    # Bang-Bang Controller
    print("🔄 Running Bang-Bang Controller...")
    bb_controller = BangBangController(params, threshold=-10)
    bb_simulator = RocketLandingSimulator(params, bb_controller)
    bb_results = bb_simulator.simulate()
    
    print(f"  Landing Time: {bb_results['landing_time']:.2f} s")
    print(f"  Landing Velocity: {bb_results['landing_velocity']:.2f} m/s")
    print(f"  Fuel Used: {bb_results['fuel_used']:.0f} N·s")
    print(f"  Success: {'✓ YES' if bb_results['success'] else '✗ NO'}")
    print()
    
    # PID Controller
    print("🎯 Running PID Controller...")
    pid_controller = PIDController(params, Kp=500, Ki=50, Kd=1000)
    pid_simulator = RocketLandingSimulator(params, pid_controller)
    pid_results = pid_simulator.simulate()
    
    print(f"  Landing Time: {pid_results['landing_time']:.2f} s")
    print(f"  Landing Velocity: {pid_results['landing_velocity']:.2f} m/s")
    print(f"  Fuel Used: {pid_results['fuel_used']:.0f} N·s")
    print(f"  Success: {'✓ YES' if pid_results['success'] else '✗ NO'}")
    print()
    
    # Comparison
    print("📊 COMPARISON")
    print("-" * 60)
    print(f"{'Metric':<25} {'Bang-Bang':<15} {'PID':<15} {'Winner'}")
    print("-" * 60)
    
    # Landing velocity (lower is better)
    bb_vel = abs(bb_results['landing_velocity'])
    pid_vel = abs(pid_results['landing_velocity'])
    vel_winner = "PID" if pid_vel < bb_vel else "Bang-Bang"
    print(f"{'Landing Velocity (m/s)':<25} {bb_vel:<15.2f} {pid_vel:<15.2f} {vel_winner}")
    
    # Landing time (lower is better)
    time_winner = "PID" if pid_results['landing_time'] < bb_results['landing_time'] else "Bang-Bang"
    print(f"{'Landing Time (s)':<25} {bb_results['landing_time']:<15.2f} {pid_results['landing_time']:<15.2f} {time_winner}")
    
    # Fuel usage (lower is better)
    fuel_winner = "PID" if pid_results['fuel_used'] < bb_results['fuel_used'] else "Bang-Bang"
    print(f"{'Fuel Used (N·s)':<25} {bb_results['fuel_used']:<15.0f} {pid_results['fuel_used']:<15.0f} {fuel_winner}")
    
    print("-" * 60)
    print()
    
    # Create comparison plot
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Controller Comparison: Bang-Bang vs PID', fontsize=16, fontweight='bold')
    
    # Altitude comparison
    axes[0, 0].plot(bb_results['time'], bb_results['altitude'], 'b-', label='Bang-Bang', linewidth=2)
    axes[0, 0].plot(pid_results['time'], pid_results['altitude'], 'r--', label='PID', linewidth=2)
    axes[0, 0].set_xlabel('Time (s)')
    axes[0, 0].set_ylabel('Altitude (m)')
    axes[0, 0].set_title('Altitude Profile')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Velocity comparison
    axes[0, 1].plot(bb_results['time'], bb_results['velocity'], 'b-', label='Bang-Bang', linewidth=2)
    axes[0, 1].plot(pid_results['time'], pid_results['velocity'], 'r--', label='PID', linewidth=2)
    axes[0, 1].set_xlabel('Time (s)')
    axes[0, 1].set_ylabel('Velocity (m/s)')
    axes[0, 1].set_title('Velocity Profile')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Thrust comparison
    axes[1, 0].plot(bb_results['thrust_time'], np.array(bb_results['thrust'])/1000, 'b-', label='Bang-Bang', linewidth=2)
    axes[1, 0].plot(pid_results['thrust_time'], np.array(pid_results['thrust'])/1000, 'r--', label='PID', linewidth=2)
    axes[1, 0].set_xlabel('Time (s)')
    axes[1, 0].set_ylabel('Thrust (kN)')
    axes[1, 0].set_title('Thrust Control Signal')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # Metrics bar chart
    metrics = ['Landing\nVelocity\n(m/s)', 'Landing\nTime\n(s)', 'Fuel Used\n(kN·s)']
    bb_values = [bb_vel, bb_results['landing_time'], bb_results['fuel_used']/1000]
    pid_values = [pid_vel, pid_results['landing_time'], pid_results['fuel_used']/1000]
    
    x = np.arange(len(metrics))
    width = 0.35
    
    axes[1, 1].bar(x - width/2, bb_values, width, label='Bang-Bang', color='blue', alpha=0.7)
    axes[1, 1].bar(x + width/2, pid_values, width, label='PID', color='red', alpha=0.7)
    axes[1, 1].set_ylabel('Value')
    axes[1, 1].set_title('Performance Metrics')
    axes[1, 1].set_xticks(x)
    axes[1, 1].set_xticklabels(metrics)
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('controller_comparison.png', dpi=150, bbox_inches='tight')
    print("📊 Comparison plot saved as 'controller_comparison.png'")
    plt.show()


if __name__ == "__main__":
    compare_controllers()
    print("\n✨ Comparison complete!\n")
