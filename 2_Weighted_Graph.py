"""
(2) 加權圖與最短路徑 - Dijkstra 演算法
用途: 找到加權圖中的最短路徑（所有權重非負）
"""

import heapq
from collections import defaultdict

class WeightedGraph:
    def __init__(self):
        """初始化加權圖"""
        self.graph = defaultdict(list)
        self.vertices = set()
    
    def add_edge(self, u, v, weight):
        """
        添加有向邊
        u: 起始節點
        v: 終止節點
        weight: 邊的權重
        """
        self.graph[u].append((v, weight))
        self.vertices.add(u)
        self.vertices.add(v)
    
    def dijkstra(self, start):
        """
        Dijkstra 演算法
        返回: {節點: (距離, 路徑)}
        """
        distances = {v: float('inf') for v in self.vertices}
        distances[start] = 0
        previous = {v: None for v in self.vertices}
        
        # 優先隊列: (距離, 節點)
        pq = [(0, start)]
        visited = set()
        
        while pq:
            current_dist, current = heapq.heappop(pq)
            
            if current in visited:
                continue
            
            visited.add(current)
            
            # 如果找到更短距離，則更新
            if current_dist > distances[current]:
                continue
            
            # 檢查所有相鄰節點
            for neighbor, weight in self.graph[current]:
                distance = current_dist + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current
                    heapq.heappush(pq, (distance, neighbor))
        
        return distances, previous
    
    def get_path(self, start, end, previous):
        """取得從 start 到 end 的路徑"""
        path = []
        current = end
        
        while current is not None:
            path.append(current)
            current = previous[current]
        
        path.reverse()
        
        if path[0] != start:
            return None  # 無路徑
        
        return path


# ===== 測試代碼 =====
if __name__ == "__main__":
    print("="*60)
    print("(2) 加權圖與最短路徑 - Dijkstra 演算法")
    print("="*60)
    
    # 創建圖
    g = WeightedGraph()
    edges = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2),
    ]
    
    for u, v, w in edges:
        g.add_edge(u, v, w)
    
    print("\n圖的邊:")
    for u, v, w in edges:
        print(f"  {u} → {v}, 權重: {w}")
    
    # 運行 Dijkstra 演算法
    start = 'A'
    distances, previous = g.dijkstra(start)
    
    print(f"\n從節點 '{start}' 開始的最短距離:")
    print("-" * 40)
    
    for node in sorted(distances.keys()):
        if distances[node] == float('inf'):
            print(f"  節點 {node}: 無法到達")
        else:
            path = g.get_path(start, node, previous)
            print(f"  節點 {node}: 距離={distances[node]}, 路徑={' → '.join(path)}")
    
    # 測試多個起點
    print("\n" + "="*60)
    print("從不同起點的最短路徑:")
    print("="*60)
    
    for start_node in ['A', 'B', 'C']:
        distances, previous = g.dijkstra(start_node)
        print(f"\n從節點 '{start_node}' 開始:")
        for node in sorted(distances.keys()):
            if distances[node] != float('inf'):
                path = g.get_path(start_node, node, previous)
                print(f"  到 {node}: {distances[node]} ({' → '.join(path)})")
