class Solution:
    def minimumMoves(self, s: str) -> int:
        i = 0
        res = 0
        startScrap = False
        while i<len(s):
            if s[i] == 'X':
                startScrap = True
            if startScrap:
                res+=1
                i+=3
                startScrap = False
                continue
            i+=1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna