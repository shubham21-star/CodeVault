# Undirected Graph Cycle

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected graph with V   vertices numbered from 0   to V - 1 , represented by an adjacency list adj[][] , where adj[u] contains all vertices adjacent to vertex u, find if the graph contains a cycle.

Return true if the graph contains a cycle; otherwise, return false.

  Note: The graph may consist of multiple connected components.

 **Examples:** 

```
Input: adj[][] = [[1, 2], [0, 2], [0, 1, 3], [2]]
Output: true
Explanation: 

1 -> 2 -> 0 -> 1 is a cycle.

``` ```
Input: adj[][] = [[1], [0, 2], [1, 3], [2]]
Output: false
Explanation: 

No cycle in the graph.

```

## Solution

**Language:** Python  
**Runtime:** 0.2 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T17:39:02.540Z  

```py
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
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/detect-cycle-in-an-undirected-graph/1)