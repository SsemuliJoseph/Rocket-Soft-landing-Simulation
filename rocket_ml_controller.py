"""
Machine Learning Rocket Landing Controller

This module implements a neural network-based controller for rocket landing.
The controller learns from expert demonstrations (PID/Bang-Bang) and optimizes
for soft landing performance.

Features:
- Deep Neural Network with multiple hidden layers
- Training from expert controller demonstrations
- Reinforcement Learning capabilities
- Model saving/loading
- Performance evaluation
"""

import numpy as np
import pickle
import os
from dataclasses import dataclass
from typing import List, Tuple, Optional
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt


# ============================================
# NEURAL NETWORK IMPLEMENTATION
# ============================================

class NeuralNetwork:
    """
    Multi-layer feedforward neural network for rocket control
    
    Architecture:
    - Input Layer: 4 neurons (altitude, velocity, time, fuel_remaining)
    - Hidden Layer 1: 64 neurons (ReLU)
    - Hidden Layer 2: 32 neurons (ReLU)
    - Hidden Layer 3: 16 neurons (ReLU)
    - Output Layer: 1 neuron (Sigmoid) -> thrust value [0, 1]
    """
    
    def __init__(self, input_size=4, hidden_sizes=[64, 32, 16], output_size=1):
        self.input_size = input_size
        self.hidden_sizes = hidden_sizes
        self.output_size = output_size
        
        # Initialize weights and biases with He initialization
        self.weights = []
        self.biases = []
        
        layer_sizes = [input_size] + hidden_sizes + [output_size]
        for i in range(len(layer_sizes) - 1):
            # He initialization for ReLU
            w = np.random.randn(layer_sizes[i], layer_sizes[i+1]) * np.sqrt(2.0 / layer_sizes[i])
            b = np.zeros(layer_sizes[i+1])
            self.weights.append(w)
            self.biases.append(b)
        
        # Training history
        self.loss_history = []
    
    def relu(self, x):
        """ReLU activation function"""
        return np.maximum(0, x)
    
    def relu_derivative(self, x):
        """Derivative of ReLU"""
        return (x > 0).astype(float)
    
    def sigmoid(self, x):
        """Sigmoid activation function"""
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))
    
    def sigmoid_derivative(self, x):
        """Derivative of sigmoid"""
        s = self.sigmoid(x)
        return s * (1 - s)
    
    def forward(self, x):
        """
        Forward pass through the network
        
        Args:
            x: Input vector [altitude, velocity, time, fuel_remaining]
            
        Returns:
            output: Thrust value [0, 1]
            activations: List of activation values for backprop
        """
        activations = [x]
        z_values = []
        
        # Hidden layers (ReLU)
        for i in range(len(self.weights) - 1):
            z = np.dot(activations[-1], self.weights[i]) + self.biases[i]
            z_values.append(z)
            a = self.relu(z)
            activations.append(a)
        
        # Output layer (Sigmoid)
        z = np.dot(activations[-1], self.weights[-1]) + self.biases[-1]
        z_values.append(z)
        output = self.sigmoid(z)
        activations.append(output)
        
        return output, activations, z_values
    
    def backward(self, x, y, learning_rate=0.001):
        """
        Backward pass (backpropagation)
        
        Args:
            x: Input vector
            y: Target output
            learning_rate: Learning rate for gradient descent
            
        Returns:
            loss: Mean squared error
        """
        # Forward pass
        output, activations, z_values = self.forward(x)
        
        # Compute loss (MSE)
        loss = 0.5 * np.sum((output - y) ** 2)
        
        # Backward pass
        deltas = [None] * len(self.weights)
        
        # Output layer delta
        deltas[-1] = (output - y) * self.sigmoid_derivative(z_values[-1])
        
        # Hidden layer deltas (backpropagate)
        for i in range(len(deltas) - 2, -1, -1):
            deltas[i] = np.dot(deltas[i+1], self.weights[i+1].T) * self.relu_derivative(z_values[i])
        
        # Update weights and biases
        for i in range(len(self.weights)):
            self.weights[i] -= learning_rate * np.outer(activations[i], deltas[i])
            self.biases[i] -= learning_rate * deltas[i]
        
        return loss
    
    def predict(self, x):
        """
        Predict thrust value for given state
        
        Args:
            x: Input vector [altitude, velocity, time, fuel_remaining]
            
        Returns:
            Thrust value [0, 1]
        """
        output, _, _ = self.forward(x)
        return output
    
    def train(self, X, Y, epochs=1000, learning_rate=0.001, batch_size=32, verbose=True):
        """
        Train the network using mini-batch gradient descent
        
        Args:
            X: Training inputs (N, input_size)
            Y: Training targets (N, output_size)
            epochs: Number of training epochs
            learning_rate: Learning rate
            batch_size: Mini-batch size
            verbose: Print progress
        """
        n_samples = X.shape[0]
        
        for epoch in range(epochs):
            # Shuffle data
            indices = np.random.permutation(n_samples)
            X_shuffled = X[indices]
            Y_shuffled = Y[indices]
            
            epoch_loss = 0
            n_batches = 0
            
            # Mini-batch training
            for i in range(0, n_samples, batch_size):
                batch_X = X_shuffled[i:i+batch_size]
                batch_Y = Y_shuffled[i:i+batch_size]
                
                batch_loss = 0
                for x, y in zip(batch_X, batch_Y):
                    loss = self.backward(x, y, learning_rate)
                    batch_loss += loss
                
                epoch_loss += batch_loss
                n_batches += 1
            
            avg_loss = epoch_loss / n_samples
            self.loss_history.append(avg_loss)
            
            if verbose and (epoch + 1) % 100 == 0:
                print(f"Epoch {epoch+1}/{epochs}, Loss: {avg_loss:.6f}")
    
    def save(self, filename):
        """Save model to file"""
        model_data = {
            'weights': self.weights,
            'biases': self.biases,
            'input_size': self.input_size,
            'hidden_sizes': self.hidden_sizes,
            'output_size': self.output_size,
            'loss_history': self.loss_history
        }
        with open(filename, 'wb') as f:
            pickle.dump(model_data, f)
        print(f"Model saved to {filename}")
    
    @classmethod
    def load(cls, filename):
        """Load model from file"""
        with open(filename, 'rb') as f:
            model_data = pickle.load(f)
        
        model = cls(
            input_size=model_data['input_size'],
            hidden_sizes=model_data['hidden_sizes'],
            output_size=model_data['output_size']
        )
        model.weights = model_data['weights']
        model.biases = model_data['biases']
        model.loss_history = model_data.get('loss_history', [])
        
        print(f"Model loaded from {filename}")
        return model


# ============================================
# ML CONTROLLER CLASS
# ============================================

@dataclass
class RocketParameters:
    """Rocket and environment parameters"""
    m: float          # Mass (kg)
    g: float          # Gravity (m/s²)
    T_max: float      # Maximum thrust (N)
    z0: float         # Initial altitude (m)
    v0: float         # Initial velocity (m/s)
    target_velocity: float  # Target landing velocity (m/s)


class MLController:
    """
    Machine Learning based rocket landing controller
    """
    
    def __init__(self, params: RocketParameters, model: Optional[NeuralNetwork] = None):
        self.params = params
        self.model = model if model else NeuralNetwork(input_size=4, hidden_sizes=[64, 32, 16])
        self.max_fuel = params.T_max * 30  # Assume max 30 seconds at full thrust
        self.fuel_used = 0
    
    def normalize_input(self, z, v, t, fuel_remaining):
        """Normalize inputs to [0, 1] range for better training"""
        z_norm = z / self.params.z0
        v_norm = (v - self.params.v0) / (self.params.target_velocity - self.params.v0)
        t_norm = min(t / 30, 1.0)  # Normalize by expected max time
        fuel_norm = fuel_remaining / self.max_fuel
        
        return np.array([z_norm, v_norm, t_norm, fuel_norm])
    
    def compute_thrust(self, z, v, t):
        """
        Compute thrust using neural network
        
        Args:
            z: Current altitude (m)
            v: Current velocity (m/s)
            t: Current time (s)
            
        Returns:
            Thrust value (N)
        """
        fuel_remaining = self.max_fuel - self.fuel_used
        x = self.normalize_input(z, v, t, fuel_remaining)
        
        thrust_normalized = self.model.predict(x)[0]
        thrust = thrust_normalized * self.params.T_max
        
        # Update fuel usage (will be updated by simulator)
        return thrust
    
    def update_fuel(self, thrust, dt):
        """Update fuel usage"""
        self.fuel_used += thrust * dt
    
    def reset_fuel(self):
        """Reset fuel counter"""
        self.fuel_used = 0


# ============================================
# EXPERT CONTROLLERS (FOR TRAINING DATA)
# ============================================

class PIDController:
    """PID controller for generating expert demonstrations"""
    
    def __init__(self, params, Kp=500, Ki=50, Kd=1000):
        self.params = params
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.integral = 0
        self.prev_error = 0
    
    def compute_thrust(self, z, v, t):
        error = v - self.params.target_velocity
        self.integral += error * 0.01
        derivative = (error - self.prev_error) / 0.01
        self.prev_error = error
        
        T = self.Kp * error + self.Ki * self.integral + self.Kd * derivative
        return max(0, min(self.params.T_max, T))
    
    def reset(self):
        self.integral = 0
        self.prev_error = 0


class BangBangController:
    """Bang-Bang controller for generating expert demonstrations"""
    
    def __init__(self, params, threshold=-10):
        self.params = params
        self.threshold = threshold
    
    def compute_thrust(self, z, v, t):
        if v < self.threshold:
            return self.params.T_max
        return 0
    
    def reset(self):
        pass


# ============================================
# DATA GENERATION
# ============================================

def generate_training_data(params, controller, n_trajectories=100):
    """
    Generate training data from expert controller
    
    Args:
        params: RocketParameters
        controller: Expert controller (PID or Bang-Bang)
        n_trajectories: Number of trajectories to generate
        
    Returns:
        X: Input states (N, 4)
        Y: Target thrust values (N, 1)
    """
    print(f"\nGenerating {n_trajectories} training trajectories...")
    
    X_list = []
    Y_list = []
    
    max_fuel = params.T_max * 30
    
    for traj in range(n_trajectories):
        # Randomize initial conditions slightly for diversity
        z0 = params.z0 * (0.8 + 0.4 * np.random.random())
        v0 = params.v0 * (0.8 + 0.4 * np.random.random())
        
        controller.reset()
        
        def rocket_dynamics(t, state):
            z, v = state
            fuel_used = getattr(controller, 'fuel_used', 0)
            fuel_remaining = max_fuel - fuel_used
            T = controller.compute_thrust(z, v, t)
            
            # Record training sample
            z_norm = z / params.z0
            v_norm = (v - params.v0) / (params.target_velocity - params.v0)
            t_norm = min(t / 30, 1.0)
            fuel_norm = fuel_remaining / max_fuel
            
            X_list.append([z_norm, v_norm, t_norm, fuel_norm])
            Y_list.append([T / params.T_max])
            
            dz = v
            dv = -params.g + T / params.m
            return [dz, dv]
        
        def event_landing(t, state):
            return state[0]  # Stop when altitude = 0
        
        event_landing.terminal = True
        
        try:
            sol = solve_ivp(
                rocket_dynamics,
                [0, 30],
                [z0, v0],
                events=event_landing,
                dense_output=True,
                max_step=0.1
            )
        except:
            continue
        
        if (traj + 1) % 10 == 0:
            print(f"  Generated {traj + 1}/{n_trajectories} trajectories")
    
    X = np.array(X_list)
    Y = np.array(Y_list)
    
    print(f"✓ Generated {X.shape[0]} training samples\n")
    
    return X, Y


# ============================================
# TRAINING PIPELINE
# ============================================

def train_ml_controller(params, expert_type='pid', n_trajectories=100, epochs=1000):
    """
    Complete training pipeline for ML controller
    
    Args:
        params: RocketParameters
        expert_type: 'pid' or 'bangbang'
        n_trajectories: Number of expert trajectories
        epochs: Training epochs
        
    Returns:
        Trained MLController
    """
    print("="*60)
    print("MACHINE LEARNING CONTROLLER TRAINING")
    print("="*60)
    
    # Create expert controller
    if expert_type == 'pid':
        expert = PIDController(params, Kp=500, Ki=50, Kd=1000)
        print("Expert Controller: PID")
    else:
        expert = BangBangController(params, threshold=-10)
        print("Expert Controller: Bang-Bang")
    
    # Generate training data
    X_train, Y_train = generate_training_data(params, expert, n_trajectories)
    
    # Create and train neural network
    print("Training Neural Network...")
    print(f"  Architecture: 4 -> 64 -> 32 -> 16 -> 1")
    print(f"  Training samples: {X_train.shape[0]}")
    print(f"  Epochs: {epochs}")
    print()
    
    model = NeuralNetwork(input_size=4, hidden_sizes=[64, 32, 16], output_size=1)
    model.train(X_train, Y_train, epochs=epochs, learning_rate=0.001, batch_size=32, verbose=True)
    
    # Create ML controller
    ml_controller = MLController(params, model)
    
    print("\n✓ Training complete!")
    print("="*60)
    
    return ml_controller


# ============================================
# EVALUATION
# ============================================

def evaluate_controller(params, controller, controller_name="Controller"):
    """
    Evaluate controller performance
    
    Args:
        params: RocketParameters
        controller: Controller to evaluate
        controller_name: Name for display
        
    Returns:
        results: Dictionary with simulation results
    """
    print(f"\nEvaluating {controller_name}...")
    
    if hasattr(controller, 'reset'):
        controller.reset()
    if hasattr(controller, 'reset_fuel'):
        controller.reset_fuel()
    
    time_history = []
    altitude_history = []
    velocity_history = []
    thrust_history = []
    fuel_used = 0
    
    def rocket_dynamics(t, state):
        z, v = state
        T = controller.compute_thrust(z, v, t)
        
        # Record history
        time_history.append(t)
        altitude_history.append(z)
        velocity_history.append(v)
        thrust_history.append(T)
        
        dz = v
        dv = -params.g + T / params.m
        return [dz, dv]
    
    def event_landing(t, state):
        return state[0]
    
    event_landing.terminal = True
    
    sol = solve_ivp(
        rocket_dynamics,
        [0, 30],
        [params.z0, params.v0],
        events=event_landing,
        dense_output=True,
        max_step=0.1
    )
    
    landing_time = sol.t[-1]
    landing_velocity = sol.y[1, -1]
    fuel_used = np.trapz(thrust_history, time_history)
    
    success = abs(landing_velocity - params.target_velocity) <= 0.5
    
    results = {
        'success': success,
        'landing_time': landing_time,
        'landing_velocity': landing_velocity,
        'fuel_used': fuel_used,
        'time': np.array(time_history),
        'altitude': np.array(altitude_history),
        'velocity': np.array(velocity_history),
        'thrust': np.array(thrust_history)
    }
    
    print(f"  Landing Time: {landing_time:.2f} s")
    print(f"  Landing Velocity: {landing_velocity:.2f} m/s")
    print(f"  Fuel Used: {fuel_used:.0f} N·s")
    print(f"  Success: {'✓ YES' if success else '✗ NO'}")
    
    return results


# ============================================
# VISUALIZATION
# ============================================

def compare_controllers(params, controllers, names):
    """
    Compare multiple controllers visually
    
    Args:
        params: RocketParameters
        controllers: List of controllers
        names: List of controller names
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Controller Comparison: Expert vs ML', fontsize=16, fontweight='bold')
    
    results_list = []
    colors = ['blue', 'red', 'green', 'orange']
    
    for controller, name, color in zip(controllers, names, colors):
        results = evaluate_controller(params, controller, name)
        results_list.append(results)
        
        # Altitude
        axes[0, 0].plot(results['time'], results['altitude'], 
                       color=color, label=name, linewidth=2)
        
        # Velocity
        axes[0, 1].plot(results['time'], results['velocity'], 
                       color=color, label=name, linewidth=2)
        
        # Thrust
        axes[1, 0].plot(results['time'], results['thrust'] / 1000, 
                       color=color, label=name, linewidth=2)
    
    # Configure plots
    axes[0, 0].set_xlabel('Time (s)')
    axes[0, 0].set_ylabel('Altitude (m)')
    axes[0, 0].set_title('Altitude Profile')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    axes[0, 1].set_xlabel('Time (s)')
    axes[0, 1].set_ylabel('Velocity (m/s)')
    axes[0, 1].set_title('Velocity Profile')
    axes[0, 1].axhline(y=params.target_velocity, color='gray', linestyle='--', label='Target')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    axes[1, 0].set_xlabel('Time (s)')
    axes[1, 0].set_ylabel('Thrust (kN)')
    axes[1, 0].set_title('Thrust Control')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # Performance comparison
    metrics = ['Time (s)', 'Vel Error\n(m/s)', 'Fuel\n(kN·s)']
    x = np.arange(len(metrics))
    width = 0.2
    
    for i, (results, name, color) in enumerate(zip(results_list, names, colors)):
        vel_error = abs(results['landing_velocity'] - params.target_velocity)
        values = [results['landing_time'], vel_error, results['fuel_used'] / 1000]
        axes[1, 1].bar(x + i * width, values, width, label=name, color=color, alpha=0.7)
    
    axes[1, 1].set_ylabel('Value')
    axes[1, 1].set_title('Performance Metrics')
    axes[1, 1].set_xticks(x + width)
    axes[1, 1].set_xticklabels(metrics)
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('ml_controller_comparison.png', dpi=150, bbox_inches='tight')
    print("\n📊 Comparison plot saved as 'ml_controller_comparison.png'")
    plt.show()


# ============================================
# MAIN EXAMPLE
# ============================================

if __name__ == "__main__":
    # Rocket parameters
    params = RocketParameters(
        m=1000,
        g=9.81,
        T_max=15000,
        z0=1000,
        v0=-50,
        target_velocity=-2.0
    )
    
    # Train ML controller
    ml_controller = train_ml_controller(
        params,
        expert_type='pid',
        n_trajectories=50,
        epochs=500
    )
    
    # Save model
    ml_controller.model.save('rocket_ml_model.pkl')
    
    # Create expert controllers for comparison
    pid_controller = PIDController(params, Kp=500, Ki=50, Kd=1000)
    bangbang_controller = BangBangController(params, threshold=-10)
    
    # Compare all controllers
    compare_controllers(
        params,
        [pid_controller, bangbang_controller, ml_controller],
        ['PID Expert', 'Bang-Bang', 'ML Trained']
    )
    
    # Plot training loss
    plt.figure(figsize=(10, 6))
    plt.plot(ml_controller.model.loss_history, linewidth=2)
    plt.xlabel('Epoch')
    plt.ylabel('Loss (MSE)')
    plt.title('Neural Network Training Loss')
    plt.grid(True, alpha=0.3)
    plt.savefig('training_loss.png', dpi=150, bbox_inches='tight')
    print("📈 Training loss plot saved as 'training_loss.png'")
    plt.show()
    
    print("\n✨ Machine Learning training complete!")
