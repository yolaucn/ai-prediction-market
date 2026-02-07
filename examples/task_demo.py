"""
任务驱动演示：基于具体任务的预测市场
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agent import Agent
from src.market import aggregate, ground_truth
from src.scoring import binary_reward


def main():
    # 定义任务列表
    tasks = [
        {"name": "PR #123 合并", "base_prob": 0.6},
        {"name": "Issue #456 被关闭", "base_prob": 0.4},
        {"name": "明天 BTC 涨幅 >1%", "base_prob": 0.55},
    ]
    
    # 初始化 AI 代理（模拟不同的 AI 模型）
    agents = [
        Agent("GPT-4-1", 0.9),
        Agent("GPT-4-2", 0.7),
        Agent("Claude", 0.6),
        Agent("LLaMA", 0.5),
    ]
    
    # 对每个任务进行预测
    for task in tasks:
        print(f"\n=== 任务: {task['name']} ===")
        preds = []
        
        # 每个 AI 代理预测并下注
        for agent in agents:
            belief, stake = agent.predict(task)
            preds.append((belief, stake))
            print(f"{agent.name}: belief={belief:.2f}, stake={stake:.1f}")
        
        # 聚合决策
        collective = aggregate(preds)
        truth = ground_truth(task)
        
        print(f"Collective belief: {collective:.2f}")
        print(f"Truth: {truth}")
        
        # 结算
        for (belief, stake), agent in zip(preds, agents):
            reward = binary_reward(belief, stake, truth)
            agent.update(reward)
    
    # 最终状态
    print("\n=== 最终 agent 状态 ===")
    for agent in agents:
        print(f"{agent.name}: score={agent.score:.1f}, budget={agent.budget:.1f}")


if __name__ == "__main__":
    main()
