from collections import defaultdict

class Solution(object):
    def validArrangement(self, pairs):
        adj = defaultdict(list)
        deg = defaultdict(int)
        for u, v in pairs:
            adj[u].append(v)
            deg[u] += 1
            deg[v] -= 1

        start = pairs[0][0]
        for node, d in deg.items():
            if d == 1:
                start = node
                break

        stack = [start]
        path = []
        while stack:
            while adj[stack[-1]]:
                stack.append(adj[stack[-1]].pop())
            path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]