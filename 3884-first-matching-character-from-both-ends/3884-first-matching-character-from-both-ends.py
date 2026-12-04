class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i,j = 0, len(s)-1
        while i<=j:
            if s[i]==s[j]:
                return i
            i+=1
            j-=1
        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna