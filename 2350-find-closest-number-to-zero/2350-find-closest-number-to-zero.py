class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        res = float('inf')
        val = nums[0]
        for i in nums:
            if abs(i)<res:
                res = abs(i)
                val = i
            elif res == abs(i):
                if val<i:
                    val = i 
        return val


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna