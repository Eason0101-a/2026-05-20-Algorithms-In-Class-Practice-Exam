"""
(4) 背包問題 (Knapsack Problem)
用途: 經典動態規劃問題，包括 0/1 背包和無界背包
"""

class Knapsack:
    """背包問題的解決方案"""
    
    @staticmethod
    def knapsack_0_1(weights, values, capacity):
        """
        0/1 背包問題（每件物品最多用一次）
        
        參數:
        - weights: 物品重量列表
        - values: 物品價值列表
        - capacity: 背包容量
        
        返回: (最大價值, 選中物品索引)
        """
        n = len(weights)
        
        # 創建 DP 表: dp[i][w] = 用前 i 件物品，背包容量 w 時的最大價值
        dp = [[0] * (capacity + 1) for _ in range(n + 1)]
        
        # 填充 DP 表
        for i in range(1, n + 1):
            for w in range(capacity + 1):
                # 當前物品無法放入
                if weights[i-1] > w:
                    dp[i][w] = dp[i-1][w]
                else:
                    # 選最大值: 不放該物品 vs 放該物品
                    dp[i][w] = max(
                        dp[i-1][w],
                        dp[i-1][w-weights[i-1]] + values[i-1]
                    )
        
        # 回溯找出選中的物品
        selected = []
        w = capacity
        for i in range(n, 0, -1):
            # 如果該物品被選中
            if dp[i][w] != dp[i-1][w]:
                selected.append(i-1)
                w -= weights[i-1]
        
        selected.reverse()
        
        return dp[n][capacity], selected
    
    @staticmethod
    def knapsack_unbounded(weights, values, capacity):
        """
        無界背包問題（每件物品可用多次）
        
        參數:
        - weights: 物品重量列表
        - values: 物品價值列表
        - capacity: 背包容量
        
        返回: (最大價值, 物品計數)
        """
        n = len(weights)
        
        # dp[w] = 背包容量 w 時的最大價值
        dp = [0] * (capacity + 1)
        count = [[] for _ in range(capacity + 1)]  # 記錄選中的物品
        
        for w in range(1, capacity + 1):
            for i in range(n):
                if weights[i] <= w:
                    new_value = dp[w - weights[i]] + values[i]
                    if new_value > dp[w]:
                        dp[w] = new_value
                        count[w] = count[w - weights[i]] + [i]
        
        return dp[capacity], count[capacity]
    
    @staticmethod
    def knapsack_with_limit(weights, values, capacity, limits):
        """
        有限背包問題（每件物品有最大使用次數限制）
        
        參數:
        - weights: 物品重量列表
        - values: 物品價值列表
        - capacity: 背包容量
        - limits: 每件物品的最大使用次數
        
        返回: (最大價值, 物品計數)
        """
        n = len(weights)
        dp = [0] * (capacity + 1)
        
        for i in range(n):
            # 逆序遍歷，避免重複使用同一物品超過限制次數
            for w in range(capacity, weights[i] - 1, -1):
                for k in range(1, limits[i] + 1):
                    if k * weights[i] <= w:
                        dp[w] = max(dp[w], dp[w - k*weights[i]] + k*values[i])
        
        return dp[capacity]


# ===== 測試代碼 =====
if __name__ == "__main__":
    print("="*60)
    print("(4) 背包問題 (Knapsack Problem)")
    print("="*60)
    
    # 測試數據
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    capacity = 8
    
    print("\n物品信息:")
    print("-" * 60)
    print("物品索引 | 重量 | 價值 | 價值/重量比")
    for i in range(len(weights)):
        ratio = values[i] / weights[i]
        print(f"   {i}    |  {weights[i]}   |  {values[i]}   |  {ratio:.2f}")
    print(f"\n背包容量: {capacity}")
    
    # 測試 1: 0/1 背包
    print("\n" + "="*60)
    print("測試 1: 0/1 背包（每件物品最多用一次）")
    print("-" * 60)
    
    max_value, selected_items = Knapsack.knapsack_0_1(weights, values, capacity)
    
    print(f"最大價值: {max_value}")
    print(f"選中物品: {selected_items}")
    
    total_weight = sum(weights[i] for i in selected_items)
    total_value = sum(values[i] for i in selected_items)
    
    print(f"選中物品詳情:")
    for idx in selected_items:
        print(f"  物品 {idx}: 重量={weights[idx]}, 價值={values[idx]}")
    print(f"總重量: {total_weight}, 總價值: {total_value}")
    
    # 測試 2: 無界背包
    print("\n" + "="*60)
    print("測試 2: 無界背包（每件物品可用多次）")
    print("-" * 60)
    
    max_value, selected_items = Knapsack.knapsack_unbounded(weights, values, capacity)
    
    print(f"最大價值: {max_value}")
    print(f"選中物品索引序列: {selected_items}")
    
    item_count = {}
    for item in selected_items:
        item_count[item] = item_count.get(item, 0) + 1
    
    print(f"物品計數:")
    total_weight = 0
    for item, count in sorted(item_count.items()):
        print(f"  物品 {item} ({weights[item]}克, {values[item]}元): {count}個")
        total_weight += weights[item] * count
    print(f"總重量: {total_weight}, 總價值: {max_value}")
    
    # 測試 3: 有限背包
    print("\n" + "="*60)
    print("測試 3: 有限背包（每件物品有限制次數）")
    print("-" * 60)
    
    limits = [1, 2, 1, 3]  # 物品限制次數
    print(f"物品限制次數: {limits}")
    
    max_value = Knapsack.knapsack_with_limit(weights, values, capacity, limits)
    print(f"最大價值: {max_value}")
    
    # 應用場景
    print("\n" + "="*60)
    print("應用場景:")
    print("="*60)
    print("0/1 背包: 投資組合選擇、資源分配（每種只有一份）")
    print("無界背包: 硬幣兌換、生產計劃（物品無限供應）")
    print("有限背包: 倉庫管理、採購計劃（每種有庫存限制）")
