class Solution:
    def twoOutOfThree(self, nums1: list[int], nums2: list[int], nums3: list[int]) -> list[int]:
        res = []
        for i in nums1:
            if (i in nums2 or i in nums3) and i not in res:
                res.append(i)
        for i in nums2:
            if (i in nums1 or i in nums3) and i not in res:
                res.append(i)
        for i in nums3:
            if (i in nums1 or i in nums2) and i not in res:
                res.append(i)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna