"""
基础演示：简单的预测市场模拟
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agent import Agent
from src.market import aggregate, ground_truth
from src.scoring import binary_reward


def main():
    # 创建不同技能水平的代理
    agents = [
        Agent("A", 0.9),
        Agent("B", 0.7),
        Agent("C", 0.5),
        Agent("D", 0.3),
    ]
    
    # 运行 10 轮预测
    for round_num in range(10):
        preds = []
        print(f"\nRound {round_num + 1}")
        
        # 收集预测
        for agent in agents:
            belief, stake = agent.predict()
            preds.append((belief, stake))
            print(f"{agent.name}: belief={belief:.2f}, stake={stake:.1f}")
        
        # 聚合和验证
        collective = aggregate(preds)
        truth = ground_truth()
        
        print(f"Collective belief: {collective:.2f}")
        print(f"Truth: {truth}")
        
        # 结算
        for (belief, stake), agent in zip(preds, agents):
            reward = binary_reward(belief, stake, truth)
            agent.update(reward)
    
    # 最终结果
    print("\nFinal agent scores:")
    for agent in agents:
        print(f"{agent.name}: score={agent.score:.1f}, budget={agent.budget:.1f}")


if __name__ == "__main__":
    main()
