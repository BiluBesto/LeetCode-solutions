class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        res = []
        for i in range(len(prices)):
            flag = 0
            j = 0
            for j in range(i+1,len(prices)):
                if not prices[j]<=prices[i]:
                    continue
                flag = 1
                break
            if flag:
                res.append(prices[i]-prices[j])
            else:
                res.append(prices[i])
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna