class Solution:
    def secondHighest(self, s: str) -> int:
        nums = set()
        for i in s:
            if i in ['1','2','3','4','5','6','7','8','9','0']:
                nums.add(int(i))
        if len(nums) == 0:
            return -1
        val = -1
        for i in nums:
            if val<i:
                val = i
        nums.remove(val)
        res = -1
        for i in nums:
            if res<i:
                res= i
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna