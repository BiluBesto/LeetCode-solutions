# LeetCode 1971. Find if Path Exists in Graph (Easy)
# The graph is undirected, so each edge (u, v) connects both u->v and v->u.
# This solution builds an adjacency list but only adds a->b direction,
# which can miss connections when the source appears only as the second vertex.
# For a correct traversal you should add both directions for each edge.

class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if source == destination:
            return True
        mappings = {}
        for a,b in edges:
            mappings.setdefault(a,[]).append(b)
            mappings.setdefault(b,[]).append(a)
        visited = [False]*n
        squeue = [source]
        while squeue:
            s = squeue.pop()
            if visited[s]:
                continue
            visited[s] = True
            if s == destination:
                return True
            if s in mappings:
                for b in mappings[s]:
                    if not visited[b]:
                        squeue.append(b)

        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna