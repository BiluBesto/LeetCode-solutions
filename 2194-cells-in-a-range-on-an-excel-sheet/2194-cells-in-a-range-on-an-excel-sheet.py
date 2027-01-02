class Solution:
    def cellsInRange(self, s: str) -> list[str]:
        ans = []
        start = ord(s[0])
        end = ord(s[3])
        for i in range(start,end+1):
            j = ord(s[1])
            while j<=ord(s[4]):
                hold = ""
                hold+=chr(i)
                hold+=chr(j)
                ans.append(hold)
                j+=1
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna