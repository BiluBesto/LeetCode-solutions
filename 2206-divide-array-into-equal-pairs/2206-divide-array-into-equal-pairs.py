class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        freqmap = {}
        if len(nums)%2!=0:
            return False
        for i in nums:
            if i not in freqmap.keys():
                freqmap[i] = 1
            else:
                freqmap[i]+=1
        for key,value in freqmap.items():
            if value%2!=0:
                return False
        return True
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna