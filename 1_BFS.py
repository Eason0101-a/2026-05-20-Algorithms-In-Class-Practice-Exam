"""
(1) BFS - 廣度優先搜尋 (Breadth-First Search)
用途: 在圖中找到最短路徑（無權圖）、遍歷圖、尋找連接元件等
"""

from collections import deque

class BFS:
    def __init__(self, vertices):
        """初始化圖"""
        self.vertices = vertices
        self.graph = [[] for _ in range(vertices)]
    
    def add_edge(self, u, v):
        """添加無向邊"""
        self.graph[u].append(v)
        self.graph[v].append(u)
    
    def bfs(self, start):
        """
        BFS 遍歷，從 start 節點開始
        返回: 訪問順序列表
        """
        visited = [False] * self.vertices
        queue = deque([start])
        visited[start] = True
        result = []
        
        while queue:
            node = queue.popleft()
            result.append(node)
            
            # 訪問所有相鄰未訪問節點
            for neighbor in self.graph[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
        
        return result
    
    def find_shortest_path(self, start, end):
        """找到從 start 到 end 的最短路徑"""
        visited = [False] * self.vertices
        queue = deque([[start]])
        visited[start] = True
        
        while queue:
            path = queue.popleft()
            node = path[-1]
            
            if node == end:
                return path
            
            for neighbor in self.graph[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    new_path = path + [neighbor]
                    queue.append(new_path)
        
        return None


# ===== 測試代碼 =====
if __name__ == "__main__":
    print("="*60)
    print("(1) BFS - 廣度優先搜尋")
    print("="*60)
    
    # 創建圖
    g = BFS(6)
    edges = [(0, 1), (0, 2), (1, 3), (2, 3), (2, 4), (3, 5), (4, 5)]
    
    for u, v in edges:
        g.add_edge(u, v)
    
    # 測試 1: BFS 遍歷
    print("\n測試 1: 從節點 0 開始的 BFS 遍歷")
    print(f"訪問順序: {g.bfs(0)}")
    
    # 測試 2: 找最短路徑
    print("\n測試 2: 找最短路徑")
    path = g.find_shortest_path(0, 5)
    print(f"從節點 0 到節點 5 的最短路徑: {path}")
    print(f"路徑長度: {len(path) - 1} 條邊")
    
    # 測試 3: 多個起點
    print("\n測試 3: 不同起點的 BFS")
    for start in range(3):
        print(f"從節點 {start} 開始: {g.bfs(start)}")
