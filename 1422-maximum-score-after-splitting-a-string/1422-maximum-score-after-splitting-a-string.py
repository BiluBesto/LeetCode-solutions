class Solution:
    def maxScore(self, s: str) -> int:
        maxs = 0
        for i in range(1,len(s)):
            set1 = s[0:i]
            set2 = s[i:len(s)]
            score = 0
            for val in set1:
                if val == '0':
                    score+=1
            for val in set2:
                if val == '1':
                    score+=1
            print(score)
            maxs = max(maxs,score)
        return maxs

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna