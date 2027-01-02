class Solution:
    def reformat(self, s: str) -> str:
        letters = [ c for c in s if c.isalpha()]
        digits = [ c for c in s if c.isdigit()]
        if abs(len(letters)- len(digits))>1:
            return ""
        if len(digits) > len(letters):
            letters, digits = digits, letters
        res = ""
        for i in range(len(digits)):
            res+=letters[i] + digits[i]
        if len(letters)>len(digits):
            res+=letters[-1]
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna