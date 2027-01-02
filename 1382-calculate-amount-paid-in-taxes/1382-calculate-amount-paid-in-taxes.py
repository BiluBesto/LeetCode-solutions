class Solution:
    def calculateTax(self, brackets: list[list[int]], income: int) -> float:
        if income == 0:
            return 0
        uppers = []
        percents = []
        res = 0
        for a,b in brackets:
            uppers.append(a)
            percents.append(b)
        for i in range(len(uppers)):
            if i>0:
                if uppers[i]-uppers[i-1]<income:
                    res+=(uppers[i]-uppers[i-1])*percents[i]/100
                    income -= (uppers[i]-uppers[i-1])
                else:
                    res+=income*percents[i]/100
                    break
            else:
                if uppers[i]<income:
                    res+=uppers[i]*percents[i]/100
                    income -= uppers[i]
                else:
                    res+=(income)*percents[i]/100
                    break
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna