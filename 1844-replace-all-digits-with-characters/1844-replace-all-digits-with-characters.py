class Solution:
    def replaceDigits(self, s: str) -> str:
        l = ""
        val = 0
        for i in s:
            if i.isalpha():
                l+=i
                val = ord(i)
            else:
                l+=str(chr(val+int(i)))
        return l

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna