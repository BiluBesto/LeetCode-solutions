class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq = {}
        for u,v in edges:
            if u in freq and freq[u] == 1:
                return u
            if v in freq and freq[v] == 1:
                return v
            if u not in freq:
                freq[u] = 1
            if v not in freq:
                freq[v] = 1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna