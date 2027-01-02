class Solution:
    def oddString(self, words: list[str]) -> str:
        a = []
        for i in words:
            l= []
            for j in range(1,len(i)):
                l.append(ord(i[j])-ord(i[j-1]))
            a.append(l)
        for j in range(len(a)):
            if a[j] not in a[:j]+a[j+1:]:
                return words[j]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna