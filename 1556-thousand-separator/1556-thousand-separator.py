class Solution:
    def thousandSeparator(self, n: int) -> str:
        s = str(n)
        s = s[::-1]
        res = '.'.join(s[i:i+3] for i in range(0,len(s),3))
        return res[::-1]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna