class Solution:
    def countEven(self, num: int) -> int:
        res = 0 
        for i in range(1,num+1):
            if sum([int(d) for d in str(i)])%2 == 0:
                res+=1

        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna