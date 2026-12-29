class Solution:
    def isAcronym(self, words: List[str], s: str) -> bool:
        if len(s)!=len(words):
            return False
        for i,val in enumerate(words):
            if val[0]!=s[i]:
                return False

        return True

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna