class Solution:
    def smallestEqual(self, nums: list[int]) -> int:
        for i,v in enumerate(nums):
            print(i%10)
            if i%10 == nums[i]:
                return i
        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna