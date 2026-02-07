"""
基础使用示例
演示如何使用 AI 预测市场模拟器
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.agent import Agent
from src.market import aggregate, ground_truth
from src.scoring import binary_reward


def main():
    print("=== AI 预测市场基础示例 ===\n")
    
    # 1. 创建 AI 代理
    agents = [
        Agent("GPT-4", 0.9),
        Agent("Claude", 0.7),
        Agent("Gemini", 0.6),
    ]
    
    # 2. 定义预测任务
    task = {
        "name": "明天会下雨",
        "base_prob": 0.7  # 真实概率 70%
    }
    
    print(f"任务: {task['name']}")
    print(f"真实概率: {task['base_prob']}\n")
    
    # 3. 收集各个 AI 的预测
    predictions = []
    for agent in agents:
        belief, stake = agent.predict(task)
        predictions.append((belief, stake))
        print(f"{agent.name:10} 预测: {belief:.2f} (下注: {stake:.1f})")
    
    # 4. 聚合形成集体决策
    collective = aggregate(predictions)
    print(f"\n集体预测: {collective:.2f}")
    
    # 5. 验证结果
    truth = ground_truth(task)
    print(f"实际结果: {'下雨了' if truth else '没下雨'}")
    
    # 6. 结算
    print("\n=== 结算结果 ===")
    for (belief, stake), agent in zip(predictions, agents):
        prediction = "会下雨" if belief > 0.5 else "不会下雨"
        reward = binary_reward(belief, stake, truth)
        correct = reward > 0
        
        print(f"{agent.name:10} 预测 {prediction:6} → {'✓' if correct else '✗'} {reward:+.1f}")


if __name__ == "__main__":
    main()
