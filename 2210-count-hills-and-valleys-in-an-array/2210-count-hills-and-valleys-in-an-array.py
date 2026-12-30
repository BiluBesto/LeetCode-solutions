class Solution:
    def countHillValley(self, nums: list[int]) -> int:
        newnums = []
        for i in nums:
            if len(newnums)>0 and newnums[-1] == i:
                continue
            newnums.append(i)
        res = 0
        for i in range(1,len(newnums)-1):
            if newnums[i-1]<newnums[i] and newnums[i+1]<newnums[i]:
                res+=1
            elif newnums[i+1]>newnums[i] and newnums[i-1]>newnums[i]:
                res+=1

        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna