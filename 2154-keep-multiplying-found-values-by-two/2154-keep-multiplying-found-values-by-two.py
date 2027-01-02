class Solution:
    def findFinalValue(self, nums: list[int], original: int) -> int:
        flag = True
        while flag:
            if original in nums:
                original*=2
                continue
            flag = False
        return original

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna