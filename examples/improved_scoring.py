"""
改进的评分机制示例
演示 Brier Score、对数评分和二次评分
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.scoring import binary_reward, brier_score_reward, log_score_reward, quadratic_reward


def main():
    print("=== 不同评分机制对比 ===\n")
    
    # 测试场景：事件发生了（truth=True）
    test_cases = [
        ("保守预测", 0.55, 100),
        ("中等信心", 0.70, 100),
        ("高度自信", 0.95, 100),
    ]
    
    print("场景：事件实际发生了 (truth=True)\n")
    print(f"{'预测类型':<12} {'belief':<8} {'二元':<10} {'Brier':<10} {'对数':<10} {'二次':<10}")
    print("-" * 70)
    
    for name, belief, stake in test_cases:
        binary = binary_reward(belief, stake, True)
        brier = brier_score_reward(belief, stake, True)
        log_score = log_score_reward(belief, stake, True)
        quad = quadratic_reward(belief, stake, True)
        
        print(f"{name:<12} {belief:<8.2f} {binary:<10.1f} {brier:<10.1f} {log_score:<10.1f} {quad:<10.1f}")
    
    print("\n" + "="*70)
    print("\n场景：事件没有发生 (truth=False)\n")
    print(f"{'预测类型':<12} {'belief':<8} {'二元':<10} {'Brier':<10} {'对数':<10} {'二次':<10}")
    print("-" * 70)
    
    test_cases_false = [
        ("保守预测", 0.45, 100),
        ("中等信心", 0.30, 100),
        ("高度自信", 0.05, 100),
    ]
    
    for name, belief, stake in test_cases_false:
        binary = binary_reward(belief, stake, False)
        brier = brier_score_reward(belief, stake, False)
        log_score = log_score_reward(belief, stake, False)
        quad = quadratic_reward(belief, stake, False)
        
        print(f"{name:<12} {belief:<8.2f} {binary:<10.1f} {brier:<10.1f} {log_score:<10.1f} {quad:<10.1f}")
    
    print("\n观察：")
    print("- 二元奖励：所有正确预测奖励相同，不区分信心度")
    print("- Brier Score：奖励高信心的正确预测")
    print("- 对数评分：严厉惩罚低信心的正确预测")
    print("- 二次评分：基于预测误差的平方，平衡奖惩")


if __name__ == "__main__":
    main()
