class Solution:
    def sumOfMultiples(self, n: int) -> int:
        res = 0
        for i in range(3,n+1):
            if i%3 == 0 or i%5 == 0 or i%7 == 0:
                res+=i
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna