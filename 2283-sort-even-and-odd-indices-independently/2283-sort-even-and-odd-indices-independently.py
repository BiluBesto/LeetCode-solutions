class Solution:
    def sortEvenOdd(self, nums: list[int]) -> list[int]:
        oddArr = []
        evenArr = []
        res = []
        for i in range(len(nums)):
            if i%2 == 0:
                evenArr.append(nums[i])
            else:
                oddArr.append(nums[i])
        oddArr.sort(reverse=True)
        evenArr.sort()
        for i in range(len(evenArr)):
            if i<len(oddArr):
                res.append(evenArr[i])
                res.append(oddArr[i])
                continue
            res.append(evenArr[i])
            break
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna