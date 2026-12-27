class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        arr = list(map(str,nums))
        arr.sort(key = lambda x:x*10,reverse = True)
        if arr[0]=='0':
            return '0'
        return "".join(arr)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna