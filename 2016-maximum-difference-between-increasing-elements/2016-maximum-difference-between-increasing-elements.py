class Solution:
    def maximumDifference(self, nums: list[int]) -> int:
        maxDiff = -1
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[j]>nums[i]:
                    maxDiff = max(maxDiff, nums[j]-nums[i])
        return maxDiff

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna