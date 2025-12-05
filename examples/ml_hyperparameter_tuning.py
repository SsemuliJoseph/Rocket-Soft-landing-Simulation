"""
Example: Machine Learning Hyperparameter Tuning

This script demonstrates systematic hyperparameter optimization for the ML controller.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)) + '/..')

from rocket_ml_controller import *
import matplotlib.pyplot as plt
import numpy as np
from itertools import product


def grid_search_hyperparameters(params, n_runs=3):
    """
    Perform grid search over hyperparameter space
    
    Tests different combinations of:
    - Learning rates
    - Hidden layer sizes
    - Training epochs
    - Number of trajectories
    """
    
    print("\n" + "="*70)
    print(" "*20 + "HYPERPARAMETER TUNING")
    print("="*70 + "\n")
    
    # Define hyperparameter grid
    learning_rates = [0.0001, 0.0005, 0.001, 0.005]
    hidden_sizes = [[32, 16], [64, 32, 16], [128, 64, 32]]
    epochs_list = [200, 500, 1000]
    n_trajectories_list = [20, 50, 100]
    
    print("🔍 Search Space:")
    print(f"  • Learning Rates: {learning_rates}")
    print(f"  • Hidden Sizes: {[str(h) for h in hidden_sizes]}")
    print(f"  • Epochs: {epochs_list}")
    print(f"  • Trajectories: {n_trajectories_list}")
    print(f"  • Total Combinations: {len(learning_rates) * len(hidden_sizes) * len(epochs_list) * len(n_trajectories_list)}")
    print()
    
    # Create expert controller for data generation
    expert = PIDController(params, Kp=500, Ki=50, Kd=1000)
    
    results = []
    best_score = float('inf')
    best_config = None
    
    # Grid search
    combination_idx = 0
    total_combinations = len(learning_rates) * len(hidden_sizes) * len(epochs_list) * len(n_trajectories_list)
    
    for lr, hidden, epochs, n_traj in product(learning_rates, hidden_sizes, epochs_list, n_trajectories_list):
        combination_idx += 1
        
        print(f"\n[{combination_idx}/{total_combinations}] Testing Configuration:")
        print(f"  LR={lr}, Hidden={hidden}, Epochs={epochs}, Trajectories={n_traj}")
        
        # Generate training data
        X_train, Y_train = generate_training_data(params, expert, n_traj)
        
        # Train model multiple times (for statistical reliability)
        losses = []
        landing_errors = []
        
        for run in range(n_runs):
            # Create and train model
            model = NeuralNetwork(input_size=4, hidden_sizes=hidden, output_size=1)
            model.train(X_train, Y_train, epochs=epochs, learning_rate=lr, 
                       batch_size=32, verbose=False)
            
            # Evaluate
            ml_controller = MLController(params, model)
            result = evaluate_controller(params, ml_controller, "")
            
            final_loss = model.loss_history[-1]
            landing_error = abs(result['landing_velocity'] - params.target_velocity)
            
            losses.append(final_loss)
            landing_errors.append(landing_error)
        
        # Average results
        avg_loss = np.mean(losses)
        avg_error = np.mean(landing_errors)
        std_error = np.std(landing_errors)
        
        config = {
            'learning_rate': lr,
            'hidden_sizes': hidden,
            'epochs': epochs,
            'n_trajectories': n_traj,
            'avg_loss': avg_loss,
            'avg_landing_error': avg_error,
            'std_landing_error': std_error,
            'score': avg_loss + avg_error * 10  # Combined score
        }
        
        results.append(config)
        
        print(f"  → Avg Loss: {avg_loss:.6f}")
        print(f"  → Avg Landing Error: {avg_error:.4f} ± {std_error:.4f} m/s")
        print(f"  → Score: {config['score']:.4f}")
        
        # Track best
        if config['score'] < best_score:
            best_score = config['score']
            best_config = config
            print(f"  ⭐ NEW BEST!")
    
    # ============================================
    # Display Results
    # ============================================
    print("\n" + "="*70)
    print(" "*25 + "RESULTS")
    print("="*70)
    
    # Sort by score
    results.sort(key=lambda x: x['score'])
    
    print("\n🏆 TOP 5 CONFIGURATIONS:")
    print("-" * 70)
    for i, config in enumerate(results[:5], 1):
        print(f"\n{i}. Score: {config['score']:.4f}")
        print(f"   Learning Rate: {config['learning_rate']}")
        print(f"   Hidden Sizes: {config['hidden_sizes']}")
        print(f"   Epochs: {config['epochs']}")
        print(f"   Trajectories: {config['n_trajectories']}")
        print(f"   Landing Error: {config['avg_landing_error']:.4f} ± {config['std_landing_error']:.4f} m/s")
    
    print("\n" + "="*70)
    print("🎯 BEST CONFIGURATION:")
    print("-" * 70)
    print(f"  Learning Rate: {best_config['learning_rate']}")
    print(f"  Hidden Sizes: {best_config['hidden_sizes']}")
    print(f"  Epochs: {best_config['epochs']}")
    print(f"  Trajectories: {best_config['n_trajectories']}")
    print(f"  Final Loss: {best_config['avg_loss']:.6f}")
    print(f"  Landing Error: {best_config['avg_landing_error']:.4f} m/s")
    print(f"  Score: {best_config['score']:.4f}")
    print("="*70)
    
    # ============================================
    # Visualize Results
    # ============================================
    visualize_tuning_results(results, best_config)
    
    # Train final model with best config
    print("\n🚀 Training Final Model with Best Configuration...")
    X_train, Y_train = generate_training_data(params, expert, best_config['n_trajectories'])
    
    final_model = NeuralNetwork(
        input_size=4,
        hidden_sizes=best_config['hidden_sizes'],
        output_size=1
    )
    
    final_model.train(
        X_train, Y_train,
        epochs=best_config['epochs'],
        learning_rate=best_config['learning_rate'],
        batch_size=32,
        verbose=True
    )
    
    # Save optimized model
    final_model.save('ml_model_optimized.pkl')
    print("\n✓ Optimized model saved to: ml_model_optimized.pkl")
    
    return best_config, results


def visualize_tuning_results(results, best_config):
    """Create visualizations of hyperparameter tuning results"""
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Hyperparameter Tuning Results', fontsize=16, fontweight='bold')
    
    # Extract data
    learning_rates = [r['learning_rate'] for r in results]
    landing_errors = [r['avg_landing_error'] for r in results]
    losses = [r['avg_loss'] for r in results]
    epochs = [r['epochs'] for r in results]
    n_traj = [r['n_trajectories'] for r in results]
    scores = [r['score'] for r in results]
    
    # Plot 1: Learning Rate vs Error
    axes[0, 0].scatter(learning_rates, landing_errors, c=scores, cmap='viridis', s=100, alpha=0.6)
    axes[0, 0].scatter([best_config['learning_rate']], [best_config['avg_landing_error']], 
                      color='red', s=200, marker='*', label='Best', zorder=10)
    axes[0, 0].set_xlabel('Learning Rate')
    axes[0, 0].set_ylabel('Landing Error (m/s)')
    axes[0, 0].set_title('Learning Rate vs Landing Error')
    axes[0, 0].set_xscale('log')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Plot 2: Epochs vs Error
    axes[0, 1].scatter(epochs, landing_errors, c=scores, cmap='viridis', s=100, alpha=0.6)
    axes[0, 1].scatter([best_config['epochs']], [best_config['avg_landing_error']], 
                      color='red', s=200, marker='*', label='Best', zorder=10)
    axes[0, 1].set_xlabel('Training Epochs')
    axes[0, 1].set_ylabel('Landing Error (m/s)')
    axes[0, 1].set_title('Epochs vs Landing Error')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Plot 3: Trajectories vs Error
    axes[1, 0].scatter(n_traj, landing_errors, c=scores, cmap='viridis', s=100, alpha=0.6)
    axes[1, 0].scatter([best_config['n_trajectories']], [best_config['avg_landing_error']], 
                      color='red', s=200, marker='*', label='Best', zorder=10)
    axes[1, 0].set_xlabel('Number of Training Trajectories')
    axes[1, 0].set_ylabel('Landing Error (m/s)')
    axes[1, 0].set_title('Training Data Size vs Landing Error')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # Plot 4: Score Distribution
    axes[1, 1].hist(scores, bins=20, color='skyblue', edgecolor='black', alpha=0.7)
    axes[1, 1].axvline(best_config['score'], color='red', linestyle='--', 
                      linewidth=2, label=f'Best: {best_config["score"]:.4f}')
    axes[1, 1].set_xlabel('Score (lower is better)')
    axes[1, 1].set_ylabel('Frequency')
    axes[1, 1].set_title('Score Distribution')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('hyperparameter_tuning_results.png', dpi=150, bbox_inches='tight')
    print("📊 Saved: hyperparameter_tuning_results.png")
    plt.show()


def quick_tune(params, param_name, param_values):
    """
    Quick tuning of a single hyperparameter
    
    Args:
        params: RocketParameters
        param_name: Name of parameter to tune
        param_values: List of values to test
    """
    
    print(f"\n🔧 Quick Tuning: {param_name}")
    print(f"Testing values: {param_values}\n")
    
    expert = PIDController(params, Kp=500, Ki=50, Kd=1000)
    
    results = []
    
    for value in param_values:
        print(f"Testing {param_name} = {value}...")
        
        if param_name == 'learning_rate':
            model = NeuralNetwork(input_size=4, hidden_sizes=[64, 32, 16])
            X_train, Y_train = generate_training_data(params, expert, 50)
            model.train(X_train, Y_train, epochs=500, learning_rate=value, 
                       batch_size=32, verbose=False)
        
        elif param_name == 'hidden_sizes':
            model = NeuralNetwork(input_size=4, hidden_sizes=value)
            X_train, Y_train = generate_training_data(params, expert, 50)
            model.train(X_train, Y_train, epochs=500, learning_rate=0.001, 
                       batch_size=32, verbose=False)
        
        elif param_name == 'epochs':
            model = NeuralNetwork(input_size=4, hidden_sizes=[64, 32, 16])
            X_train, Y_train = generate_training_data(params, expert, 50)
            model.train(X_train, Y_train, epochs=value, learning_rate=0.001, 
                       batch_size=32, verbose=False)
        
        ml_controller = MLController(params, model)
        result = evaluate_controller(params, ml_controller, "")
        
        results.append({
            'value': value,
            'loss': model.loss_history[-1],
            'landing_error': abs(result['landing_velocity'] - params.target_velocity)
        })
        
        print(f"  Loss: {results[-1]['loss']:.6f}, Error: {results[-1]['landing_error']:.4f} m/s\n")
    
    # Plot results
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    values_plot = [str(r['value']) for r in results]
    losses = [r['loss'] for r in results]
    errors = [r['landing_error'] for r in results]
    
    ax1.plot(values_plot, losses, 'bo-', linewidth=2, markersize=8)
    ax1.set_xlabel(param_name)
    ax1.set_ylabel('Training Loss')
    ax1.set_title(f'{param_name} vs Training Loss')
    ax1.grid(True, alpha=0.3)
    
    ax2.plot(values_plot, errors, 'ro-', linewidth=2, markersize=8)
    ax2.set_xlabel(param_name)
    ax2.set_ylabel('Landing Error (m/s)')
    ax2.set_title(f'{param_name} vs Landing Error')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(f'quick_tune_{param_name}.png', dpi=150, bbox_inches='tight')
    print(f"📊 Saved: quick_tune_{param_name}.png")
    plt.show()
    
    # Find best
    best = min(results, key=lambda x: x['loss'] + x['landing_error'] * 10)
    print(f"\n🎯 Best {param_name}: {best['value']}")
    print(f"   Loss: {best['loss']:.6f}")
    print(f"   Landing Error: {best['landing_error']:.4f} m/s\n")


def main():
    # Rocket parameters
    params = RocketParameters(
        m=1000, g=9.81, T_max=15000,
        z0=1000, v0=-50, target_velocity=-2.0
    )
    
    print("="*70)
    print(" "*15 + "ML HYPERPARAMETER TUNING EXAMPLES")
    print("="*70)
    print("\nChoose tuning method:")
    print("  1. Full Grid Search (comprehensive but slow ~30 min)")
    print("  2. Quick Tune - Learning Rate")
    print("  3. Quick Tune - Hidden Layer Sizes")
    print("  4. Quick Tune - Training Epochs")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    if choice == '1':
        # Full grid search
        best_config, all_results = grid_search_hyperparameters(params, n_runs=3)
    
    elif choice == '2':
        # Quick tune learning rate
        quick_tune(params, 'learning_rate', [0.0001, 0.0005, 0.001, 0.005, 0.01])
    
    elif choice == '3':
        # Quick tune hidden sizes
        quick_tune(params, 'hidden_sizes', [
            [32, 16],
            [64, 32, 16],
            [128, 64, 32],
            [128, 64, 32, 16]
        ])
    
    elif choice == '4':
        # Quick tune epochs
        quick_tune(params, 'epochs', [100, 200, 500, 1000, 2000])
    
    else:
        print("Invalid choice. Running quick tune on learning rate...")
        quick_tune(params, 'learning_rate', [0.0001, 0.0005, 0.001, 0.005])
    
    print("\n✨ Hyperparameter tuning complete!")


if __name__ == "__main__":
    main()
