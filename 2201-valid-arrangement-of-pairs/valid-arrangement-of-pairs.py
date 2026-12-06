from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)
        res = []
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1 
            degree[v] -= 1 
        start = pairs[0][0]
        for node, value in degree.items():
            if value == 1:
                start = node
                break
        def dfs(node):
            while graph[node]:
                nxt = graph[node].pop()
                dfs(nxt)
                res.append([node, nxt])

        dfs(start)
        return res[::-1]