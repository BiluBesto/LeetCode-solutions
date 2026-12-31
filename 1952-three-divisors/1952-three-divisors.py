class Solution:
    def isThree(self, n: int) -> bool:
        divCount =0
        for i in range(1,n+1):
            if n%i==0:
                divCount+=1
        return divCount == 3

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna