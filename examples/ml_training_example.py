"""
Example: Train Machine Learning Controller

This script demonstrates the complete training pipeline for the ML controller.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/..')

from rocket_ml_controller import *
import matplotlib.pyplot as plt
import numpy as np


def main():
    print("\n" + "="*70)
    print(" "*15 + "ML CONTROLLER TRAINING EXAMPLE")
    print("="*70 + "\n")
    
    # ============================================
    # STEP 1: Define Rocket Parameters
    # ============================================
    print("📋 STEP 1: Defining Rocket Parameters")
    print("-" * 70)
    
    params = RocketParameters(
        m=1000,              # Mass: 1000 kg
        g=9.81,              # Earth gravity
        T_max=15000,         # Max thrust: 15 kN
        z0=1000,             # Initial altitude: 1000 m
        v0=-50,              # Initial velocity: -50 m/s (falling)
        target_velocity=-2.0  # Target landing: -2 m/s (gentle touchdown)
    )
    
    print(f"  ✓ Mass: {params.m} kg")
    print(f"  ✓ Gravity: {params.g} m/s²")
    print(f"  ✓ Max Thrust: {params.T_max/1000} kN")
    print(f"  ✓ Initial Altitude: {params.z0} m")
    print(f"  ✓ Initial Velocity: {params.v0} m/s")
    print(f"  ✓ Target Landing Velocity: {params.target_velocity} m/s")
    print()
    
    # ============================================
    # STEP 2: Train with PID Expert
    # ============================================
    print("🎓 STEP 2: Training with PID Expert")
    print("-" * 70)
    print("  Training ML controller by learning from PID controller...")
    print()
    
    ml_controller_pid = train_ml_controller(
        params,
        expert_type='pid',
        n_trajectories=50,   # Generate 50 expert demonstrations
        epochs=500           # Train for 500 epochs
    )
    
    # Save model
    model_path_pid = 'ml_model_pid_expert.pkl'
    ml_controller_pid.model.save(model_path_pid)
    print(f"\n✓ Model saved to: {model_path_pid}")
    
    # ============================================
    # STEP 3: Train with Bang-Bang Expert
    # ============================================
    print("\n🎓 STEP 3: Training with Bang-Bang Expert")
    print("-" * 70)
    print("  Training ML controller by learning from Bang-Bang controller...")
    print()
    
    ml_controller_bb = train_ml_controller(
        params,
        expert_type='bangbang',
        n_trajectories=50,
        epochs=500
    )
    
    # Save model
    model_path_bb = 'ml_model_bangbang_expert.pkl'
    ml_controller_bb.model.save(model_path_bb)
    print(f"\n✓ Model saved to: {model_path_bb}")
    
    # ============================================
    # STEP 4: Evaluate All Controllers
    # ============================================
    print("\n📊 STEP 4: Evaluating All Controllers")
    print("-" * 70)
    
    # Create expert controllers
    pid_expert = PIDController(params, Kp=500, Ki=50, Kd=1000)
    bb_expert = BangBangController(params, threshold=-10)
    
    # Evaluate each controller
    print("\n1. PID Expert Controller")
    results_pid_expert = evaluate_controller(params, pid_expert, "PID Expert")
    
    print("\n2. Bang-Bang Expert Controller")
    results_bb_expert = evaluate_controller(params, bb_expert, "Bang-Bang Expert")
    
    print("\n3. ML Controller (PID-trained)")
    results_ml_pid = evaluate_controller(params, ml_controller_pid, "ML (PID-trained)")
    
    print("\n4. ML Controller (Bang-Bang-trained)")
    results_ml_bb = evaluate_controller(params, ml_controller_bb, "ML (BB-trained)")
    
    # ============================================
    # STEP 5: Compare Performance
    # ============================================
    print("\n📈 STEP 5: Performance Comparison")
    print("-" * 70)
    
    controllers = [pid_expert, bb_expert, ml_controller_pid, ml_controller_bb]
    names = ['PID Expert', 'Bang-Bang Expert', 'ML (PID)', 'ML (BB)']
    results = [results_pid_expert, results_bb_expert, results_ml_pid, results_ml_bb]
    
    # Print comparison table
    print("\nController              Success   Landing V    Fuel Used     Time")
    print("-" * 70)
    for name, res in zip(names, results):
        success_mark = "✓" if res['success'] else "✗"
        print(f"{name:<22} {success_mark:<9} "
              f"{res['landing_velocity']:>7.2f} m/s  "
              f"{res['fuel_used']:>9.0f} N·s  "
              f"{res['landing_time']:>6.2f} s")
    print()
    
    # ============================================
    # STEP 6: Visualize Results
    # ============================================
    print("🎨 STEP 6: Creating Visualizations")
    print("-" * 70)
    
    # Plot 1: Training Loss Curves
    fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    ax1.plot(ml_controller_pid.model.loss_history, 'b-', linewidth=2, label='PID Expert')
    ax1.set_xlabel('Epoch')
    ax1.set_ylabel('Loss (MSE)')
    ax1.set_title('Training Loss: PID Expert')
    ax1.grid(True, alpha=0.3)
    ax1.legend()
    
    ax2.plot(ml_controller_bb.model.loss_history, 'r-', linewidth=2, label='Bang-Bang Expert')
    ax2.set_xlabel('Epoch')
    ax2.set_ylabel('Loss (MSE)')
    ax2.set_title('Training Loss: Bang-Bang Expert')
    ax2.grid(True, alpha=0.3)
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig('training_loss_comparison.png', dpi=150, bbox_inches='tight')
    print("  ✓ Saved: training_loss_comparison.png")
    
    # Plot 2: Performance Comparison
    compare_controllers(params, controllers, names)
    print("  ✓ Saved: ml_controller_comparison.png")
    
    # Plot 3: Detailed Trajectory Comparison
    fig2, axes = plt.subplots(2, 2, figsize=(14, 10))
    colors = ['blue', 'red', 'green', 'orange']
    
    for res, name, color in zip(results, names, colors):
        # Altitude
        axes[0, 0].plot(res['time'], res['altitude'], 
                       color=color, label=name, linewidth=2, alpha=0.7)
        # Velocity
        axes[0, 1].plot(res['time'], res['velocity'], 
                       color=color, label=name, linewidth=2, alpha=0.7)
        # Thrust
        axes[1, 0].plot(res['time'], res['thrust']/1000, 
                       color=color, label=name, linewidth=2, alpha=0.7)
        # Phase plane
        axes[1, 1].plot(res['altitude'], res['velocity'], 
                       color=color, label=name, linewidth=2, alpha=0.7)
    
    axes[0, 0].set_xlabel('Time (s)')
    axes[0, 0].set_ylabel('Altitude (m)')
    axes[0, 0].set_title('Altitude vs Time')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    axes[0, 1].set_xlabel('Time (s)')
    axes[0, 1].set_ylabel('Velocity (m/s)')
    axes[0, 1].set_title('Velocity vs Time')
    axes[0, 1].axhline(y=params.target_velocity, color='gray', 
                       linestyle='--', alpha=0.5, label='Target')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    axes[1, 0].set_xlabel('Time (s)')
    axes[1, 0].set_ylabel('Thrust (kN)')
    axes[1, 0].set_title('Thrust Control')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    axes[1, 1].set_xlabel('Altitude (m)')
    axes[1, 1].set_ylabel('Velocity (m/s)')
    axes[1, 1].set_title('Phase Plane (z vs v)')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('detailed_trajectory_comparison.png', dpi=150, bbox_inches='tight')
    print("  ✓ Saved: detailed_trajectory_comparison.png")
    
    plt.show()
    
    # ============================================
    # STEP 7: Summary
    # ============================================
    print("\n" + "="*70)
    print(" "*20 + "✨ TRAINING COMPLETE!")
    print("="*70)
    print("\n📁 Generated Files:")
    print(f"  • {model_path_pid} - ML model (PID expert)")
    print(f"  • {model_path_bb} - ML model (Bang-Bang expert)")
    print("  • training_loss_comparison.png")
    print("  • ml_controller_comparison.png")
    print("  • detailed_trajectory_comparison.png")
    print("\n💡 Next Steps:")
    print("  1. Load models with: model = NeuralNetwork.load('ml_model_pid_expert.pkl')")
    print("  2. Try different parameters in examples/ml_hyperparameter_tuning.py")
    print("  3. Test on different planets (Moon, Mars) in examples/ml_transfer_learning.py")
    print("\n🚀 Happy Landing!")
    print()


if __name__ == "__main__":
    main()
