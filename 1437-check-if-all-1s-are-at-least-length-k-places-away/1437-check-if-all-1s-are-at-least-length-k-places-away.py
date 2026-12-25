class Solution:
    def kLengthApart(self, s: list[int], k: int) -> bool:
        ct = 0
        a = []
        for i in s:
            if i == 0:
                ct+=1
            else:
                a.append(ct)
                ct = 0
        if len(a)<=1:
            return True
        a.pop(0)
        return min(a)>=k

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna