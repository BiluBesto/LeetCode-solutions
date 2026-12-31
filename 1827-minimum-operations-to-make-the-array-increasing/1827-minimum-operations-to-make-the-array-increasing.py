class Solution:
    def minOperations(self, nums: List[int]) -> int:
        prev = nums[0]
        ans = 0
        for i in range(1,len(nums)):
            if prev>=nums[i]:
                temp = nums[i]
                nums[i] = prev + 1
                prev = nums[i]
                ans+= (prev - temp) 
            else:
                prev = nums[i]           
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna