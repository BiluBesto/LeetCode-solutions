class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        res = 0
        for i in words:
            if i == s[0:len(i)]:
                res+=1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna