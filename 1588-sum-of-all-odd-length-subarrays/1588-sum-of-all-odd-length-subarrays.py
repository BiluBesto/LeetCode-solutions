class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        res = 0
        for i in range(0,len(arr)):
            for j in range(i, len(arr),2):
                res += sum(arr[i:j+1])
                print(sum(arr[i:j+1]))
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna