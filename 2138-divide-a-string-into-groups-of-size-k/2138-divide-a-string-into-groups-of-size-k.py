class Solution:
    def divideString(self, s: str, k: int, fill: str) -> list[str]:
        res = []
        for i in range(0,len(s),k):
            newWord = ""
            if i+k-1<len(s):
                newWord = s[i:i+k]
            else:
                newWord = s[i:len(s)%k + i] + fill*(k-len(s)%k)
            res.append(newWord)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna