"""
市场聚合和真实事件模拟
"""
import random
from typing import List, Tuple


def aggregate(predictions: List[Tuple[float, float]]) -> float:
    """
    使用加权平均聚合多个预测
    
    Args:
        predictions: 预测列表，每个元素为 (belief, stake)
        
    Returns:
        加权平均后的集体预测概率
        
    Example:
        >>> preds = [(0.7, 50), (0.6, 30), (0.8, 20)]
        >>> aggregate(preds)
        0.685
    """
    total_stake = sum(stake for _, stake in predictions)
    if total_stake == 0:
        return 0.5
    return sum(belief * stake for belief, stake in predictions) / total_stake


def ground_truth(task: dict = None, default_prob: float = 0.6) -> bool:
    """
    模拟真实事件结果
    
    Args:
        task: 任务字典，可包含 base_prob 字段
        default_prob: 默认概率（当 task 为 None 时使用）
        
    Returns:
        事件是否发生（True/False）
    """
    if task is None:
        prob = default_prob
    else:
        prob = task.get("base_prob", default_prob)
    
    return random.random() < prob
