class Solution:
    def maxAscendingSum(self, nums: list[int]) -> int:
        start = end = 0
        curSum = 0
        bestSum = 0
        for i in range(1,len(nums)):
            if nums[i]>nums[i-1]:
                end = i
            else:
                curSum = sum(nums[start:end+1])
                bestSum = max(bestSum,curSum)
                start = i
                end = i
        bestSum = max(bestSum, sum(nums[start:end+1]))
        return bestSum

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna