"""
评分规则实现
"""
import math


def binary_reward(belief: float, stake: float, truth: bool) -> float:
    """
    二元评分：预测对了全赢，错了全输
    
    Args:
        belief: 预测概率 (0-1)
        stake: 下注金额
        truth: 实际结果
        
    Returns:
        奖励金额（正数为盈利，负数为亏损）
    """
    prediction = belief > 0.5
    correct = prediction == truth
    return stake if correct else -stake


def brier_score_reward(belief: float, stake: float, truth: bool) -> float:
    """
    Brier Score 评分：奖励准确的概率估计
    
    Args:
        belief: 预测概率 (0-1)
        stake: 下注金额
        truth: 实际结果
        
    Returns:
        奖励金额（基于预测质量）
        
    Note:
        belief 越接近真实结果，奖励越高
    """
    if truth:
        return stake * (2 * belief - 1)
    else:
        return stake * (1 - 2 * belief)


def log_score_reward(belief: float, stake: float, truth: bool) -> float:
    """
    对数评分：严格激励真实概率估计
    
    Args:
        belief: 预测概率 (0-1)
        stake: 下注金额
        truth: 实际结果
        
    Returns:
        奖励金额（对数尺度）
        
    Note:
        对极端错误预测惩罚很重
    """
    # 避免 log(0)
    belief = max(min(belief, 0.99), 0.01)
    
    if truth:
        return stake * math.log(belief)
    else:
        return stake * math.log(1 - belief)


def quadratic_reward(belief: float, stake: float, truth: bool) -> float:
    """
    二次评分：基于预测误差的平方
    
    Args:
        belief: 预测概率 (0-1)
        stake: 下注金额
        truth: 实际结果
        
    Returns:
        奖励金额
    """
    target = 1.0 if truth else 0.0
    error = (belief - target) ** 2
    return stake * (1 - error)
