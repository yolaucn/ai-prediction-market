# AI Prediction Market Simulator

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/yolaucn/ai-prediction-market?style=social)](https://github.com/yolaucn/ai-prediction-market/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/yolaucn/ai-prediction-market?style=social)](https://github.com/yolaucn/ai-prediction-market/network/members)

English | [简体中文](README.md)

A Python simulator for multi-agent AI prediction markets using market mechanisms to aggregate collective intelligence

> 🎓 **Learning Project**: Learn about multi-agent AI systems, collective intelligence, and market mechanisms by implementing a prediction market

## 💡 Core Idea

Use **market mechanisms** to let multiple AI models predict and bet on events, expressing confidence through "real money", and ultimately forming collective wisdom through weighted aggregation.

## 🎯 Learning Objectives

Through this project, you will learn:

- 📊 **Prediction Market Principles**: Understand how to aggregate information using market mechanisms
- 🤖 **Multi-Agent Systems**: Simulate collaboration and competition among multiple AI agents
- 🧮 **Scoring Rule Design**: Compare different incentive mechanisms (Binary, Brier Score, Logarithmic, etc.)
- 💰 **Dynamic Budget Management**: Implement performance-based resource allocation
- 🎲 **Probability & Statistics**: Handle uncertainty and random events
- 🏗️ **Python Project Structure**: Modular design and code organization

## 🚀 Quick Start

### Installation

```bash
# Clone the project
git clone https://github.com/yolaucn/ai-prediction-market.git
cd ai-prediction-market

# Using uv (recommended)
uv sync

# Or using pip
pip install -r requirements.txt
```

### Run Examples

```bash
# 1. Basic demo: Observe a simple prediction market
python examples/basic_demo.py

# 2. Task-driven: Predict specific scenarios (PR merge, Issue closure, etc.)
python examples/task_demo.py

# 3. Usage example: Single prediction demonstration
python examples/basic_usage.py

# 4. Scoring comparison: Understand differences between scoring rules
python examples/improved_scoring.py

# 5. Run tests: Verify core functionality
python tests/test_basic.py
```

### Example Descriptions

#### `basic_demo.py` - Basic Demo
Simplest prediction market simulation with 10 rounds of abstract predictions:
- 4 agents with different skill levels (A/B/C/D)
- Observe how collective wisdom forms
- See how budgets adjust dynamically

**Best for**: Beginners understanding basic concepts

#### `task_demo.py` - Task-Driven Demo
Predictions based on specific tasks:
- Simulate AI models (GPT-4, Claude, LLaMA)
- Predict real scenarios (PR merge, BTC price movement)
- Each task has different true probabilities

**Best for**: Understanding practical applications

#### `basic_usage.py` - Usage Example
Complete workflow for a single prediction:
- Create agents → Predict → Aggregate → Verify → Settle
- Detailed code comments, suitable for learning API usage

**Best for**: Learning how to use this project as a library

#### `improved_scoring.py` - Scoring Comparison
Compare 4 scoring rules:
- Binary Scoring
- Brier Score
- Logarithmic Scoring
- Quadratic Scoring

**Best for**: Deep understanding of incentive mechanism design

## 📚 Learning Path

### Step 1: Understand Basic Concepts (30 min)

1. **Read theory documentation**
   ```bash
   cat docs/THEORY.md
   ```

2. **Run basic demo**
   ```bash
   python examples/basic_demo.py
   ```

### Step 2: Explore Task-Driven Mode (30 min)

1. **Run task demo**
   ```bash
   python examples/task_demo.py
   ```

2. **Modify task parameters**
   - Open `examples/task_demo.py`
   - Change `base_prob` (true probability)
   - Add new task scenarios

### Step 3: Compare Scoring Mechanisms (45 min)

1. **Run scoring comparison**
   ```bash
   python examples/improved_scoring.py
   ```

2. **Experiment with different scoring rules**
   - Modify scoring function in `examples/task_demo.py`
   - Change from `binary_reward` to `brier_score_reward`

### Step 4: Read Core Code (1 hour)

1. **Agent class** (`src/agent.py`)
2. **Market aggregation** (`src/market.py`)
3. **Scoring rules** (`src/scoring.py`)

### Step 5: Hands-On Practice (2-3 hours)

Create your own scenarios, implement custom agents, and design new scoring rules.

## 📖 Usage Example

```python
from src.agent import Agent
from src.market import aggregate, ground_truth
from src.scoring import binary_reward

# Create AI agents
agents = [
    Agent("GPT-4", skill=0.9),
    Agent("Claude", skill=0.7),
]

# Define task
task = {"name": "PR merge", "base_prob": 0.6}

# Collect predictions
predictions = [agent.predict(task) for agent in agents]

# Aggregate decisions
collective_belief = aggregate(predictions)

# Verify result
truth = ground_truth(task)

# Settlement
for (belief, stake), agent in zip(predictions, agents):
    reward = binary_reward(belief, stake, truth)
    agent.update(reward)
```

## 📁 Project Structure

```
ai-prediction-market/
├── src/                        # Core modules
│   ├── __init__.py            # Package initialization
│   ├── agent.py               # Agent class definition
│   ├── market.py              # Market aggregation logic
│   └── scoring.py             # Scoring rules
├── examples/                   # Example code
│   ├── basic_demo.py          # Basic demo
│   ├── task_demo.py           # Task-driven demo
│   ├── basic_usage.py         # Usage example
│   └── improved_scoring.py    # Scoring comparison
├── tests/                      # Test modules
│   └── test_basic.py          # Basic tests
├── docs/                       # Documentation
│   ├── ARCHITECTURE.md        # Architecture design
│   └── THEORY.md              # Theoretical foundation
└── [Configuration files]
```

## 🎮 Application Scenarios

- **CI/CD Prediction**: Predict if PRs will pass, Issues will be closed
- **Market Prediction**: Cryptocurrency price movements, stock trends
- **Risk Assessment**: Multi-model collaborative project risk evaluation
- **Collective Decision-Making**: Aggregate multiple AI opinions using market mechanisms

## 🔧 Scoring Rules

### Binary Scoring
Win all if correct, lose all if wrong. Simple and intuitive.

### Brier Score
Rewards accurate probability estimates, encourages high-confidence correct predictions.

### Logarithmic Scoring
Strictly incentivizes true probability estimates, heavily penalizes extreme errors.

### Quadratic Scoring
Based on squared prediction error, balances rewards and penalties.

## 📚 Documentation

- [Architecture Design](docs/ARCHITECTURE.md) - System architecture and core components
- [Theoretical Foundation](docs/THEORY.md) - Prediction markets and collective intelligence theory

## 🔧 Future Improvements

- [ ] Add more scoring mechanisms
- [ ] Support continuous value predictions
- [ ] Integrate real AI APIs
- [ ] Visualize prediction results
- [ ] Add more task scenarios
- [ ] Implement reinforcement learning strategies

## 📝 License

MIT License

## 🤝 Contributing

Issues and Pull Requests are welcome! See [Contributing Guide](CONTRIBUTING.md).

## 📧 Contact

For questions or suggestions, please submit an Issue.
