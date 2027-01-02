class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        res = 0
        while True:
            for i in range(len(tickets)):
                if i == k and tickets[i]==1:
                    res+=1
                    return res
                if tickets[i]==0:
                    continue
                tickets[i]-=1
                res+=1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna