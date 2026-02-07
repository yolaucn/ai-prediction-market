# AI Prediction Market Simulator

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/yolaucn/ai-prediction-market?style=social)](https://github.com/yolaucn/ai-prediction-market/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/yolaucn/ai-prediction-market?style=social)](https://github.com/yolaucn/ai-prediction-market/network/members)

[English](README_EN.md) | 简体中文

一个基于市场机制聚合集体智慧的多智能体 AI 预测市场模拟器

> 🎓 **学习项目**：通过实现预测市场来学习 AI 多智能体系统、集体智慧和市场机制

## 💡 核心思想

通过**市场机制**让多个 AI 模型对事件进行预测和下注，用"真金白银"表达信心程度，最终通过加权聚合形成集体智慧。

## 🎯 学习目标

通过这个项目，你将学习：

- 📊 **预测市场原理**：理解如何用市场机制聚合信息
- 🤖 **多智能体系统**：模拟多个 AI 代理的协作与竞争
- 🧮 **评分规则设计**：对比不同的激励机制（二元、Brier Score、对数评分等）
- 💰 **动态预算管理**：实现基于表现的资源分配
- 🎲 **概率与统计**：处理不确定性和随机事件
- 🏗️ **Python 项目结构**：模块化设计和代码组织

## 📚 学习路径

### 第一步：理解基础概念（30分钟）

1. **阅读理论文档**
   ```bash
   # 了解预测市场和集体智慧
   cat docs/THEORY.md
   ```

2. **运行基础演示**
   ```bash
   # 观察简单的预测市场如何运作
   python examples/basic_demo.py
   ```
   
   **观察要点**：
   - 不同技能水平的代理预测差异
   - 集体预测如何通过加权平均形成
   - 预算如何随表现动态调整

### 第二步：探索任务驱动模式（30分钟）

1. **运行任务演示**
   ```bash
   # 看看如何预测具体任务
   python examples/task_demo.py
   ```

2. **修改任务参数**
   - 打开 `examples/task_demo.py`
   - 修改 `base_prob`（真实概率）
   - 添加新的任务场景
   - 观察结果变化

### 第三步：对比评分机制（45分钟）

1. **运行评分对比**
   ```bash
   # 理解不同评分规则的差异
   python examples/improved_scoring.py
   ```

2. **实验不同评分规则**
   - 修改 `examples/task_demo.py` 中的评分函数
   - 从 `binary_reward` 改为 `brier_score_reward`
   - 观察代理行为的变化

3. **思考问题**：
   - 哪种评分规则更鼓励准确的概率估计？
   - 为什么对数评分对错误预测惩罚更重？

### 第四步：阅读核心代码（1小时）

1. **Agent 类** (`src/agent.py`)
   - 代理如何生成预测？
   - 技能水平如何影响预测质量？
   - 预算如何更新？

2. **市场聚合** (`src/market.py`)
   - 加权平均的实现
   - 为什么下注多的代理权重大？

3. **评分规则** (`src/scoring.py`)
   - 四种评分规则的数学原理
   - 各自的优缺点

### 第五步：动手实践（2-3小时）

#### 练习 1：添加新的代理策略

```python
# 在 src/agent.py 中添加
class ConservativeAgent(Agent):
    """保守型代理：总是预测接近 0.5"""
    def predict(self, task=None):
        belief, stake = super().predict(task)
        # 拉向 0.5
        belief = 0.5 + (belief - 0.5) * 0.3
        return belief, stake
```

#### 练习 2：实现新的评分规则

```python
# 在 src/scoring.py 中添加
def custom_reward(belief: float, stake: float, truth: bool) -> float:
    """你的自定义评分规则"""
    # TODO: 实现你的想法
    pass
```

#### 练习 3：创建新的应用场景

在 `examples/` 中创建 `my_scenario.py`：
- 定义你感兴趣的预测任务
- 设置不同的代理组合
- 运行多轮模拟并分析结果

### 第六步：深入研究（进阶）

1. **实现强化学习**
   - 让代理从历史中学习
   - 动态调整预测策略

2. **可视化结果**
   - 使用 matplotlib 绘制预测曲线
   - 展示代理表现随时间的变化

3. **集成真实 API**
   - 接入 OpenAI/Anthropic API
   - 让真实的 AI 模型参与预测

4. **扩展到其他领域**
   - 股票市场预测
   - 天气预报
   - 体育比赛结果

## 🎯 特性

- 🤖 模拟不同能力的 AI 代理（GPT-4, Claude, LLaMA 等）
- 💰 基于预算和信心的动态下注机制
- 📊 加权聚合多个预测形成集体决策
- 🎲 真实事件模拟和奖惩反馈
- 📈 长期表现追踪和预算调整
- 🔧 多种评分规则（二元、Brier Score、对数评分等）

## 🚀 快速开始

### 安装依赖

```bash
# 克隆项目
git clone https://github.com/yolaucn/ai-prediction-market.git
cd ai-prediction-market

# 使用 uv（推荐）
uv sync

# 或使用 pip
pip install -r requirements.txt
```

### 运行示例

```bash
# 1. 基础演示：观察简单的预测市场
python examples/basic_demo.py

# 2. 任务驱动：预测具体场景（PR 合并、Issue 关闭等）
python examples/task_demo.py

# 3. 使用示例：单次预测演示
python examples/basic_usage.py

# 4. 评分机制对比：理解不同评分规则的差异
python examples/improved_scoring.py

# 5. 运行测试：验证核心功能
python tests/test_basic.py
```

### 示例说明

#### `basic_demo.py` - 基础演示
最简单的预测市场模拟，10 轮抽象预测：
- 4 个不同技能水平的代理（A/B/C/D）
- 观察集体智慧如何形成
- 查看预算如何动态调整

**适合**：初学者理解基本概念

#### `task_demo.py` - 任务驱动演示
基于具体任务的预测：
- 模拟 AI 模型（GPT-4, Claude, LLaMA）
- 预测真实场景（PR 合并、BTC 涨跌）
- 每个任务有不同的真实概率

**适合**：理解实际应用场景

#### `basic_usage.py` - 使用示例
单次预测的完整流程：
- 创建代理 → 预测 → 聚合 → 验证 → 结算
- 代码注释详细，适合学习 API 用法

**适合**：学习如何使用本项目作为库

#### `improved_scoring.py` - 评分对比
对比 4 种评分规则：
- 二元评分（Binary）
- Brier Score
- 对数评分（Logarithmic）
- 二次评分（Quadratic）

**适合**：深入理解激励机制设计

## 📖 使用示例

```python
from src.agent import Agent
from src.market import aggregate, ground_truth
from src.scoring import binary_reward

# 创建 AI 代理
agents = [
    Agent("GPT-4", skill=0.9),
    Agent("Claude", skill=0.7),
]

# 定义任务
task = {"name": "PR 合并", "base_prob": 0.6}

# 收集预测
predictions = [agent.predict(task) for agent in agents]

# 聚合决策
collective_belief = aggregate(predictions)

# 验证结果
truth = ground_truth(task)

# 结算
for (belief, stake), agent in zip(predictions, agents):
    reward = binary_reward(belief, stake, truth)
    agent.update(reward)
```

## 📁 项目结构

```
ai-prediction-market/
├── src/                        # 核心模块
│   ├── __init__.py            # 包初始化
│   ├── agent.py               # Agent 类定义
│   ├── market.py              # 市场聚合逻辑
│   └── scoring.py             # 评分规则
├── examples/                   # 示例代码
│   ├── basic_demo.py          # 基础演示
│   ├── task_demo.py           # 任务驱动演示
│   ├── basic_usage.py         # 使用示例
│   └── improved_scoring.py    # 评分对比
├── docs/                       # 文档
│   ├── ARCHITECTURE.md        # 架构设计
│   └── THEORY.md              # 理论基础
├── README.md                  # 项目说明
├── LICENSE                    # MIT 许可证
├── CONTRIBUTING.md            # 贡献指南
└── pyproject.toml             # 项目配置
```

## 🎮 应用场景

- **CI/CD 预测**：预测 PR 是否会通过、Issue 是否会被关闭
- **市场预测**：加密货币涨跌、股票走势
- **风险评估**：多模型协作评估项目风险
- **集体决策**：用市场机制聚合多个 AI 的意见

## 📊 工作原理

1. **预测阶段**：每个 AI 代理基于自身能力生成预测概率和下注金额
2. **聚合阶段**：使用加权平均计算集体预测（下注越多权重越大）
3. **验证阶段**：揭晓真实结果
4. **结算阶段**：根据评分规则计算奖惩
5. **学习阶段**：根据表现动态调整预算

## 🔧 评分规则

### 二元评分（Binary Scoring）
```python
from src.scoring import binary_reward
reward = binary_reward(belief, stake, truth)
```
预测对了全赢，错了全输。简单直观，适合博彩场景。

### Brier Score
```python
from src.scoring import brier_score_reward
reward = brier_score_reward(belief, stake, truth)
```
奖励准确的概率估计，鼓励高信心的正确预测。

### 对数评分（Logarithmic Scoring）
```python
from src.scoring import log_score_reward
reward = log_score_reward(belief, stake, truth)
```
严格激励真实概率估计，对极端错误预测惩罚很重。

### 二次评分（Quadratic Scoring）
```python
from src.scoring import quadratic_reward
reward = quadratic_reward(belief, stake, truth)
```
基于预测误差的平方，平衡奖惩机制。

## 📚 文档

- [架构设计](docs/ARCHITECTURE.md) - 系统架构和核心组件
- [理论基础](docs/THEORY.md) - 预测市场和集体智慧理论

## 🔧 改进方向

- [ ] 添加更多评分机制
- [ ] 支持连续值预测
- [ ] 集成真实 AI API
- [ ] 可视化预测结果
- [ ] 添加更多任务场景
- [ ] 实现强化学习策略

## 📝 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！详见 [贡献指南](CONTRIBUTING.md)。

## 📧 联系方式

如有问题或建议，请提交 Issue。
