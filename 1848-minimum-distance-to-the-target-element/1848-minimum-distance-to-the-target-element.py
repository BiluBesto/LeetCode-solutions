class Solution:
    def getMinDistance(self, nums: list[int], target: int, start: int) -> int:
        res = float('inf')
        for i,v in enumerate(nums):
            if v == target:
                res = min(res,abs(i-start))
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna