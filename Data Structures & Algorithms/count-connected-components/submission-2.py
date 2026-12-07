class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited=set()

        graph=defaultdict(list)
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        count=0
        def dfs(node):
            visited.add(node)
            for nei in graph[node]:
                if nei not in visited:
                    dfs(nei)
        for i in range(n):
            if i not in visited:
                count+=1
                dfs(i)
        return count
        