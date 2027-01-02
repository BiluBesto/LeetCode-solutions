class Solution:
    def thousandSeparator(self, n: int) -> str:
        s = str(n)
        if len(s)<4:
            return s
        news = ""
        for i in range(len(s),-1,-3):
            print(i)
        return news

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna