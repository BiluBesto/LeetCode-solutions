class Solution:
    def prefixCount(self, words: list[str], pref: str) -> int:
        res = 0
        for i in words:
            if i[0:len(pref)] == pref:
                res+=1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna