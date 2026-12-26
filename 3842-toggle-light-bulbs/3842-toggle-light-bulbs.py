class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = [0]*101
        res = []
        for i in bulbs:
            freq[i]+=1
        for i in range(len(freq)):
            if freq[i]%2==1:
                res.append(i)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna