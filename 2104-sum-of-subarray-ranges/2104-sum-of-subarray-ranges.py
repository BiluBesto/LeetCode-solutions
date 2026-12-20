class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res = 0
        n = len(nums)
        for i in range(n):
            hi = lo = nums[i]
            for j in range(i+1,n):
                hi = max(hi,nums[j])
                lo = min(lo,nums[j])
                res+= hi - lo
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna