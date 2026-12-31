class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        D = [(x,y) for x,y in zip(s1,s2) if x!=y]
        return len(D) == 0 or (len(D)==2 and D[0][0] == D[1][1] and D[0][1] == D[1][0])

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna