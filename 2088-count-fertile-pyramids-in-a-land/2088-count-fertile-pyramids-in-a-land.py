class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(G):
            ans, prv = 0, [0] * len(G[0])
            for row in G:
                cur = row[:]
                for c in range(1, len(row) - 1):
                    if row[c]:
                        above = min(prv[c - 1], prv[c], prv[c + 1])
                        cur[c] += above
                        ans += above
                prv = cur

            return ans
        return count(grid)+count(grid[::-1])
    

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna