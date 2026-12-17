class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        d = [nan, *(b - a for a, b in pairwise(nums)), nan]
        n = len(d)
        left = [1]*(n)
        right = [1]*(n)
        for i in range(1,n):
            if d[i]==d[i-1]:
                left[i] = left[i-1]+1
        for i in range(n-2,-1,-1):
            if d[i+1] == d[i]:
                right[i] = right[i+1] + 1
        res = max(left) + 1
        for j in range(1,n-2):
            s = d[j] + d[j+1]
            l = left[j-1] if 2*d[j-1] == s else 0
            r = right[j+2] if 2*d[j+2] == s else 0
            res = max(res,l+2+r)

        return min(res,len(nums)-1)+1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna