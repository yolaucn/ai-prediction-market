"""
AI Prediction Market Simulator
一个基于市场机制聚合集体智慧的多智能体 AI 预测市场模拟器
"""

from .agent import Agent
from .market import aggregate, ground_truth
from .scoring import (
    binary_reward,
    brier_score_reward,
    log_score_reward,
    quadratic_reward,
)

__version__ = "0.1.0"
__all__ = [
    "Agent",
    "aggregate",
    "ground_truth",
    "binary_reward",
    "brier_score_reward",
    "log_score_reward",
    "quadratic_reward",
]
