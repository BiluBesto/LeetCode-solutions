class Solution:
    def findKDistantIndices(self, nums: list[int], key: int, k: int) -> list[int]:
        indiceKeys = []
        for val,i in enumerate(nums):
            if i == key:
                indiceKeys.append(val)
        print(indiceKeys)
        res = []
        for i in range(len(nums)):
            for v in indiceKeys:
                if abs(i-v)<=k:
                    res.append(i)
                    break
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna