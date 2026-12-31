class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        res = ""
        cnt = 1
        for i in s:
            if cnt<=k:
                if i != " ":
                    res+=i
                else:
                    res+=i
                    cnt+=1
            else:
                break
        actRes = res
        if res[-1] == " ":
            actRes = res[0:len(res)-1]
        return actRes

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna