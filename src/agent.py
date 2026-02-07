"""
Agent 类定义
"""
import random


class Agent:
    """
    AI 预测代理
    
    Attributes:
        name: 代理名称
        skill: 技能水平 (0-1)，越高预测越准确
        score: 历史累计得分
        budget: 可用预算
    """
    
    def __init__(self, name, skill):
        self.name = name
        self.skill = skill
        self.score = 0.0
        self.budget = 100.0
    
    def predict(self, task=None):
        """
        生成预测
        
        Args:
            task: 可选的任务字典，包含 base_prob 等信息
            
        Returns:
            (belief, stake): 预测概率和下注金额
        """
        if task is None:
            # 简单预测模式
            noise = random.uniform(-0.5, 0.5) * (1 - self.skill)
            belief = min(max(0.5 + noise, 0.01), 0.99)
        else:
            # 任务驱动预测模式
            base = task.get("base_prob", 0.5)
            noise = random.uniform(-0.5, 0.5) * (1 - self.skill)
            belief = min(max(base + noise, 0.01), 0.99)
        
        stake = random.uniform(10, self.budget * self.skill)
        return belief, stake
    
    def update(self, reward):
        """
        更新代理状态
        
        Args:
            reward: 本轮奖励（正数为盈利，负数为亏损）
        """
        self.score += reward
        self.budget = max(10, self.budget + reward * 0.1)
    
    def __repr__(self):
        return f"Agent(name={self.name}, skill={self.skill:.2f}, score={self.score:.1f}, budget={self.budget:.1f})"
