class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        ans = max(nums)*k
        for i in range(2,k+1):
            ans+=i-1
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna