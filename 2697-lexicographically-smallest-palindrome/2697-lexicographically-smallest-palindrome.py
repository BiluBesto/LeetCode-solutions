class Solution:
    def makeSmallestPalindrome(self, si: str) -> str:
        s = [ch for ch in si]
        print(s)
        for i in range(len(s)//2):
            if s[i]<s[len(s)-i-1]:
                s[len(s)-i-1] = s[i]
            elif s[len(s)-i-1]<s[i]:
                s[i] = s[len(s)-i-1]
        return "".join(s)        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna