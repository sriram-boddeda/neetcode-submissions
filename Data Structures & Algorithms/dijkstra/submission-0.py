class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {i:[] for i in range(n)}
        for u,v,w in edges:
            adj[u].append((v,w))

        
        distances = {}

        min_heap = [(0, src)]

        while min_heap:
            d, u = heapq.heappop(min_heap)

            if u in distances:
                continue
            
            distances[u] = d

            for v, weight in adj[u]:
                if v not in distances:
                    heapq.heappush(min_heap, (d + weight, v))
            
        for i in range(n):
            if i not in distances:
                distances[i] = -1
        
        return distances