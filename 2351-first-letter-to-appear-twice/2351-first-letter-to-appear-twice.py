class Solution:
    def repeatedCharacter(self, s: str) -> str:
        word = [0]*26
        for c in s:
            if word[ord(c) - ord('a')] == 1:
                return c
            else:
                word[ord(c) - ord('a')] += 1
        return 'a'

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna