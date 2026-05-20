"""
(3) 負權重與最短路徑 - Bellman-Ford 演算法
用途: 在有負權重邊的圖中找最短路徑，能檢測負權重環
"""

from collections import defaultdict

class NegativeWeightGraph:
    def __init__(self):
        """初始化圖"""
        self.edges = []
        self.vertices = set()
    
    def add_edge(self, u, v, weight):
        """
        添加邊（支持負權重）
        u: 起始節點
        v: 終止節點
        weight: 邊的權重（可以是負數）
        """
        self.edges.append((u, v, weight))
        self.vertices.add(u)
        self.vertices.add(v)
    
    def bellman_ford(self, start):
        """
        Bellman-Ford 演算法
        返回: (distances, previous, has_negative_cycle)
        - distances: 從 start 到各節點的最短距離
        - previous: 用於重建路徑
        - has_negative_cycle: 是否存在負權重環
        """
        distances = {v: float('inf') for v in self.vertices}
        distances[start] = 0
        previous = {v: None for v in self.vertices}
        
        # 第 1-2 步: 放鬆邊 (vertices - 1) 次
        for _ in range(len(self.vertices) - 1):
            for u, v, weight in self.edges:
                if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                    distances[v] = distances[u] + weight
                    previous[v] = u
        
        # 第 3 步: 檢查負權重環
        has_negative_cycle = False
        for u, v, weight in self.edges:
            if distances[u] != float('inf') and distances[u] + weight < distances[v]:
                has_negative_cycle = True
                break
        
        return distances, previous, has_negative_cycle
    
    def get_path(self, start, end, previous):
        """取得路徑"""
        path = []
        current = end
        
        while current is not None:
            path.append(current)
            current = previous[current]
        
        path.reverse()
        
        if path[0] != start:
            return None
        
        return path


# ===== 測試代碼 =====
if __name__ == "__main__":
    print("="*60)
    print("(3) 負權重與最短路徑 - Bellman-Ford 演算法")
    print("="*60)
    
    # 測試 1: 有負權重但無負環的圖
    print("\n測試 1: 有負權重的圖（無負環）")
    print("-" * 60)
    
    g1 = NegativeWeightGraph()
    edges1 = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', -3),
        ('B', 'D', 2),
        ('C', 'D', 4),
        ('C', 'E', 5),
        ('D', 'E', -1),
    ]
    
    for u, v, w in edges1:
        g1.add_edge(u, v, w)
    
    print("圖的邊:")
    for u, v, w in edges1:
        print(f"  {u} → {v}, 權重: {w}")
    
    start = 'A'
    distances, previous, has_cycle = g1.bellman_ford(start)
    
    print(f"\n從節點 '{start}' 開始的最短距離:")
    print(f"負權重環存在: {has_cycle}")
    print("-" * 40)
    
    for node in sorted(distances.keys()):
        if distances[node] == float('inf'):
            print(f"  節點 {node}: 無法到達")
        else:
            path = g1.get_path(start, node, previous)
            print(f"  節點 {node}: 距離={distances[node]}, 路徑={' → '.join(path)}")
    
    # 測試 2: 有負權重環的圖
    print("\n" + "="*60)
    print("測試 2: 有負權重環的圖")
    print("-" * 60)
    
    g2 = NegativeWeightGraph()
    edges2 = [
        ('A', 'B', 1),
        ('B', 'C', -3),
        ('C', 'A', 1),  # 形成環 A→B→C→A，權重=1-3+1=-1（負環）
        ('B', 'D', 2),
    ]
    
    for u, v, w in edges2:
        g2.add_edge(u, v, w)
    
    print("圖的邊:")
    for u, v, w in edges2:
        print(f"  {u} → {v}, 權重: {w}")
    
    start = 'A'
    distances, previous, has_cycle = g2.bellman_ford(start)
    
    print(f"\n檢測結果:")
    print(f"  發現負權重環: {has_cycle}")
    if has_cycle:
        print(f"  ⚠️  該圖存在負權重環，最短路徑無定義！")
    
    # 比較: Dijkstra vs Bellman-Ford
    print("\n" + "="*60)
    print("Dijkstra vs Bellman-Ford 對比")
    print("="*60)
    print("Dijkstra:")
    print("  - 只適用於非負權重")
    print("  - 時間複雜度: O((V+E)logV) - 更快")
    print("  - 貪心算法")
    print("\nBellman-Ford:")
    print("  - 適用於負權重")
    print("  - 能檢測負權重環")
    print("  - 時間複雜度: O(VE) - 較慢")
    print("  - 動態規劃方法")
