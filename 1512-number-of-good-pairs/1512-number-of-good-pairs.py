class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        res = 0
        n = len(nums)
        for i in range(n):
            for j  in range(i+1,n):
                if nums[i]==nums[j]:
                    res+=1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna