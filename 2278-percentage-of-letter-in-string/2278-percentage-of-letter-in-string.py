class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        freq = [0]*26
        for i in s:
            freq[ord(i)-ord('a')]+=1
        return int(freq[ord(letter)-ord('a')]/len(s)*100)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna