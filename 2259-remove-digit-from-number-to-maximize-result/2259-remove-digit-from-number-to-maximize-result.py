class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        a = []
        for i in range(len(number)):
            if number[i] == digit:
                a.append(int(number[0:i]+number[i+1:]))
        return str(max(a))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna