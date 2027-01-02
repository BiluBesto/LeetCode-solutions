class Solution:
    def countOperations(self, nums1: int, nums2: int) -> int:
        res = 0
        while nums1!=0 and nums2!=0:
            if nums1>=nums2:
                nums1 = nums1-nums2
            else:
                nums2 = nums2-nums1
            res+=1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna