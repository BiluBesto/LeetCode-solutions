class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        cones = 0
        n = len(s)
        for i in s:
            if i == '1':
                cones+=1
        res = ""
        while cones>1:
            res+="1"
            cones-=1
        while len(res)<n-1:
            res+="0"
        res+="1"
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna