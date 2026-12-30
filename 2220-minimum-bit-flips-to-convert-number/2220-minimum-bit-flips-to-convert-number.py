class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        ansbits = start^goal
        res = 0
        while ansbits!=0:
            if ansbits%2==1:
                res+=1
            ansbits//=2
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna