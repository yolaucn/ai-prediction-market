"""
基础功能测试
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agent import Agent
from src.market import aggregate, ground_truth
from src.scoring import binary_reward, brier_score_reward


def test_agent_creation():
    """测试代理创建"""
    agent = Agent("TestAgent", 0.8)
    assert agent.name == "TestAgent"
    assert agent.skill == 0.8
    assert agent.score == 0.0
    assert agent.budget == 100.0
    print("✓ Agent creation test passed")


def test_prediction():
    """测试预测生成"""
    agent = Agent("TestAgent", 0.9)
    belief, stake = agent.predict()
    assert 0 < belief < 1
    assert stake > 0
    print("✓ Prediction test passed")


def test_aggregate():
    """测试聚合功能"""
    predictions = [
        (0.7, 50),
        (0.6, 30),
        (0.8, 20),
    ]
    result = aggregate(predictions)
    expected = (0.7 * 50 + 0.6 * 30 + 0.8 * 20) / 100
    assert abs(result - expected) < 0.001
    print("✓ Aggregate test passed")


def test_binary_reward():
    """测试二元评分"""
    # 预测正确
    reward = binary_reward(0.7, 100, True)
    assert reward == 100
    
    # 预测错误
    reward = binary_reward(0.7, 100, False)
    assert reward == -100
    
    print("✓ Binary reward test passed")


def test_brier_score():
    """测试 Brier Score"""
    # 高信心正确预测
    reward = brier_score_reward(0.9, 100, True)
    assert abs(reward - 80) < 0.1  # 100 * (2 * 0.9 - 1)
    
    # 低信心正确预测
    reward = brier_score_reward(0.6, 100, True)
    assert abs(reward - 20) < 0.1  # 100 * (2 * 0.6 - 1)
    
    print("✓ Brier score test passed")


if __name__ == "__main__":
    test_agent_creation()
    test_prediction()
    test_aggregate()
    test_binary_reward()
    test_brier_score()
    print("\n✅ All tests passed!")
