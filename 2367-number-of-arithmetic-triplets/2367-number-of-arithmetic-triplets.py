class Solution:
    def arithmeticTriplets(self, nums: list[int], diff: int) -> int:
        res =0
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1,len(nums)):
                    if nums[j] - nums[i] ==diff and nums[k] - nums[j]==diff:
                        res+=1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna