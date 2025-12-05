# Contributing to Rocket Landing Simulator

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

---

## 🤝 How to Contribute

### Types of Contributions

1. **Bug Reports** - Found an issue? Let us know!
2. **Feature Requests** - Have an idea? Share it!
3. **Code Contributions** - Ready to code? Submit a PR!
4. **Documentation** - Improve guides and examples
5. **Examples** - Create new scenarios and use cases

---

## 🐛 Reporting Bugs

### Before Submitting
- Check existing issues
- Verify it's reproducible
- Test with latest version

### Bug Report Template
```markdown
**Description:** Brief description of the bug

**To Reproduce:**
1. Step 1
2. Step 2
3. Step 3

**Expected Behavior:** What should happen

**Actual Behavior:** What actually happens

**Environment:**
- OS: [e.g., Windows 10]
- Python Version: [e.g., 3.9.5]
- Package Versions: numpy 1.21.0, scipy 1.7.0, matplotlib 3.4.0

**Code to Reproduce:**
```python
# Minimal example
from rocket_soft_landing import *
# ...
```

**Additional Context:** Any other relevant information
```

---

## 💡 Feature Requests

### Template
```markdown
**Feature Description:** Clear description of the feature

**Use Case:** Why is this useful?

**Proposed Solution:** How could this be implemented?

**Alternatives:** Other approaches considered?

**Examples:** Code examples if applicable
```

---

## 🔧 Code Contributions

### Getting Started

1. **Fork the Repository**
   ```bash
   git clone https://github.com/yourusername/rocket-landing-simulator.git
   cd rocket-landing-simulator
   ```

2. **Create a Branch**
   ```bash
   git checkout -b feature/my-new-feature
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Make Changes**
   - Write clean, readable code
   - Follow existing style
   - Add comments where needed

5. **Test Your Changes**
   ```bash
   python test_rocket.py
   ```

6. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "Add: Brief description of changes"
   ```

7. **Push to Your Fork**
   ```bash
   git push origin feature/my-new-feature
   ```

8. **Submit Pull Request**
   - Go to GitHub
   - Click "New Pull Request"
   - Fill out PR template

---

## 📝 Coding Standards

### Python Style Guide

Follow [PEP 8](https://pep8.org/) with these specifics:

**Naming Conventions:**
```python
# Classes: PascalCase
class RocketSimulator:
    pass

# Functions/Methods: snake_case
def compute_thrust():
    pass

# Constants: UPPER_SNAKE_CASE
MAX_VELOCITY = 100

# Variables: snake_case
landing_time = 10.5
```

**Docstrings:**
```python
def simulate_landing(params: RocketParameters) -> dict:
    """
    Simulate rocket landing with given parameters
    
    Args:
        params: RocketParameters object with simulation settings
        
    Returns:
        dict: Results containing time, altitude, velocity, etc.
        
    Example:
        >>> params = RocketParameters(m=1000, g=9.81, ...)
        >>> results = simulate_landing(params)
        >>> print(results['landing_time'])
        8.45
    """
    pass
```

**Type Hints:**
```python
from typing import List, Tuple, Optional

def process_data(
    values: List[float],
    threshold: float = 0.0
) -> Tuple[float, float]:
    """Always use type hints for function parameters"""
    return min(values), max(values)
```

---

## 🧪 Testing Guidelines

### Before Submitting PR

1. **Run Existing Tests**
   ```bash
   python test_rocket.py
   ```

2. **Test Your Feature**
   ```python
   # Create test for your new feature
   def test_my_feature():
       # Setup
       params = RocketParameters(...)
       
       # Execute
       result = my_new_function(params)
       
       # Verify
       assert result['success'] == True
       assert abs(result['value'] - expected) < 0.01
   ```

3. **Test Edge Cases**
   - Extreme values (very large/small)
   - Boundary conditions (z=0, v=0)
   - Invalid inputs
   - Missing parameters

4. **Manual Testing**
   - Run simulation with your changes
   - Verify output makes physical sense
   - Check plots are correct

---

## 📚 Documentation Guidelines

### Code Comments
```python
# Good: Explains WHY
# Use adaptive timestep to handle stiff equations
sol = solve_ivp(...)

# Bad: States the obvious
# Call solve_ivp function
sol = solve_ivp(...)
```

### README Sections
When adding features, update:
- Main README.md
- QUICK_START.md (if user-facing)
- Examples README (if example added)

### Example Scripts
```python
"""
Example: Feature Name

This example demonstrates [clear description]

Key Concepts:
- Concept 1
- Concept 2

Run: python examples/my_example.py
"""

def example_function():
    """Clear docstring"""
    
    print("\n" + "="*60)
    print("EXAMPLE TITLE")
    print("="*60 + "\n")
    
    # Step 1: Setup (with comments)
    params = RocketParameters(...)
    
    # Step 2: Execute
    results = simulate(...)
    
    # Step 3: Display results
    print(f"Result: {results['value']:.2f}")
    
    # Step 4: Visualization
    plt.plot(...)
    plt.show()

if __name__ == "__main__":
    example_function()
```

---

## 🎨 UI/Visualization Guidelines

### Matplotlib Plots
```python
# Use consistent style
plt.figure(figsize=(12, 8))
plt.plot(time, altitude, 'b-', linewidth=2, label='Altitude')
plt.xlabel('Time (s)', fontsize=12)
plt.ylabel('Altitude (m)', fontsize=12)
plt.title('Rocket Trajectory', fontsize=14, fontweight='bold')
plt.legend(fontsize=10)
plt.grid(True, alpha=0.3)
plt.tight_layout()
```

### Web GUI (HTML/CSS/JS)
```javascript
// Use clear variable names
const rocketMass = 1000;
const gravity = 9.81;

// Comment complex logic
// RK4 integration step: k1 -> k2 -> k3 -> k4 -> combine
const k1 = computeDerivative(t, y);
...

// Use consistent formatting
function simulateRocket(params) {
    // Clear function structure
    // 1. Validate inputs
    // 2. Initialize state
    // 3. Run simulation loop
    // 4. Return results
}
```

---

## 🌟 Feature Ideas

Want to contribute but not sure what to add? Here are some ideas:

### Easy (Good First Issues)
- [ ] Add more example scenarios (Jupiter, Venus, etc.)
- [ ] Improve error messages
- [ ] Add input validation
- [ ] Create unit tests
- [ ] Fix typos in documentation

### Medium
- [ ] Add 2D landing (x-z plane with lateral control)
- [ ] Implement wind/drag effects
- [ ] Add fuel consumption tracking
- [ ] Create Jupyter notebook tutorials
- [ ] Add animation export (GIF/MP4)

### Advanced
- [ ] 3D visualization with real rocket model
- [ ] Multi-stage rocket simulation
- [ ] Real-time simulation mode
- [ ] Machine learning controller
- [ ] Distributed parameter optimization

---

## 🎯 Pull Request Checklist

Before submitting, ensure:

- [ ] Code follows PEP 8 style guide
- [ ] All functions have docstrings
- [ ] Type hints are used
- [ ] Tests pass (`python test_rocket.py`)
- [ ] Manual testing completed
- [ ] Documentation updated (if needed)
- [ ] Examples added (if feature is user-facing)
- [ ] Commit messages are clear
- [ ] No unnecessary files included (*.pyc, __pycache__, etc.)

### PR Template
```markdown
**Description:**
Brief description of changes

**Type of Change:**
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Example addition
- [ ] Performance improvement

**Changes Made:**
- Change 1
- Change 2
- Change 3

**Testing:**
- [ ] Ran test_rocket.py (all pass)
- [ ] Manual testing completed
- [ ] Added new tests (if applicable)

**Checklist:**
- [ ] Code follows style guide
- [ ] Docstrings added
- [ ] Type hints used
- [ ] Documentation updated
- [ ] Examples updated

**Screenshots (if applicable):**
[Add screenshots of plots/GUI changes]
```

---

## 📞 Getting Help

- **Questions:** Open an issue with "Question:" prefix
- **Discussion:** Start a discussion on GitHub
- **Ideas:** Create issue with "Enhancement:" prefix

---

## 🏆 Recognition

Contributors will be:
- Listed in README.md (Contributors section)
- Mentioned in release notes
- Appreciated in commit messages

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## 🙏 Thank You!

Every contribution helps make this project better. Whether it's:
- Fixing a typo
- Reporting a bug
- Adding a feature
- Improving docs

**All contributions are valued!** 🚀✨

---

**Questions?** Open an issue or start a discussion!
