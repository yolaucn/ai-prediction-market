# 架构设计

## 核心组件

### 1. AIAgent（AI 代理）

```python
class AIAgent:
    - name: 代理名称
    - skill: 技能水平 (0-1)
    - score: 历史得分
    - budget: 可用预算
```

**职责**：
- 基于任务生成预测概率（belief）
- 决定下注金额（stake）
- 维护自身状态（得分、预算）

### 2. 聚合器（Aggregator）

```python
def aggregate(predictions):
    return weighted_average(beliefs, stakes)
```

**职责**：
- 收集所有代理的预测
- 使用加权平均计算集体预测
- 权重由下注金额决定

### 3. 真实世界模拟（Ground Truth）

```python
def ground_truth(task):
    return random.random() < task["base_prob"]
```

**职责**：
- 根据任务的真实概率生成结果
- 模拟不确定性

### 4. 结算系统（Settlement）

```python
reward = stake if (belief > 0.5) == truth else -stake
```

**职责**：
- 比较预测与真实结果
- 计算奖惩
- 更新代理状态

## 数据流

```
任务定义 → AI 代理预测 → 聚合决策 → 真实结果 → 结算奖惩 → 更新状态
   ↑                                                        ↓
   └────────────────────── 循环迭代 ──────────────────────┘
```

## 关键算法

### 预测生成

```python
belief = base_prob + noise * (1 - skill)
stake = random(10, budget * skill)
```

- 技能高的代理噪声小，预测更准
- 技能高的代理敢下更多注

### 加权聚合

```python
collective = Σ(belief_i * stake_i) / Σ(stake_i)
```

- 下注越多，权重越大
- 模拟市场价格发现机制

### 预算调整

```python
budget = max(10, budget + reward * 0.1)
```

- 表现好的代理预算增加
- 保证最低预算避免破产

## 扩展点

1. **评分机制**：可替换为 Brier Score、对数评分等
2. **预测策略**：可实现更复杂的预测算法
3. **任务类型**：支持连续值、多分类等
4. **学习机制**：添加强化学习、贝叶斯更新等
