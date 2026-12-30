from collections import deque

class Solution:
    def isCycle(self, adj: list) -> bool:
        V = len(adj)
        visited = [False] * V

        def bfs(start: int) -> bool:
            queue = deque([(start, -1)])  # (current_node, parent_node)
            visited[start] = True

            while queue:
                node, parent = queue.popleft()

                for neighbor in adj[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        queue.append((neighbor, node))
                    elif neighbor != parent:
                        # Visited neighbor that isn't the parent means a cycle
                        return True
            return False

        # Check all connected components
        for i in range(V):
            if not visited[i]:
                if bfs(i):
                    return True

        return False