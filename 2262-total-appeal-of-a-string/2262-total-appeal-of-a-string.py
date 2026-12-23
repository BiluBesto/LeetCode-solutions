class Solution:
    def appealSum(self, s: str) -> int:
        last = [0]*26
        cur = ans = 0
        for i,ch in enumerate(s):
            c = ord(ch)-97
            cur += i + 1 - last[c]
            ans+=cur
            last[c] = i+1
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna