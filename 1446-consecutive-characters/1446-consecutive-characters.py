class Solution:
    def maxPower(self, s: str) -> int:
        cur = ans = 1
        for i in range(1,len(s)):
            if s[i-1]==s[i]:
                cur+=1
            else:
                ans = max(ans,cur)
                cur = 1
        ans = max(ans,cur)
        return ans


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna