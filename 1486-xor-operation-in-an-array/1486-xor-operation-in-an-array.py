class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        nums= []
        res = start
        for i in range(n):
            nums.append(start+2*i)
        for i in range(1,len(nums)):
            res=res^nums[i]
        return res


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna