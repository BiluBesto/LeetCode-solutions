class Solution:
    def mostFrequent(self, nums: list[int], key: int) -> int:
        targetmap = {}
        for i in range(len(nums)-1):
            if nums[i]==key:
                if nums[i+1] in targetmap:
                    targetmap[nums[i+1]] += 1
                else:
                    targetmap[nums[i+1]] = 1
        maxv = 0
        res = 0
        for i in targetmap.keys():
            if maxv < targetmap[i]:
                res = i
                maxv = targetmap[i]
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna