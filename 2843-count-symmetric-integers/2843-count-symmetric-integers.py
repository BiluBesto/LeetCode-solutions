class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        count = 0
        for i in range(low,high+1):
            if len(str(i))%2!=0:
                continue
            n = len(str(i))
            lp = rp = 0
            lp = sum([int(k) for k in str(i)[0:n//2]])
            rp = sum([int(k) for k in str(i)[n//2:n]])
            if lp == rp:
                count+=1
        return count 

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna