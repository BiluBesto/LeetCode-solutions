class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        sepflag = True
        numflag = False
        newel = ""
        new = set()
        for i in word:
            if sepflag and i in ['1','2','3','4','5','6','7','8','9','0']:
                sepflag = False
                numflag = True
                newel = i
            elif numflag and i in ['1','2','3','4','5','6','7','8','9','0']:
                newel+=i
            elif i not in ['1','2','3','4','5','6','7','8','9','0']:
                sepflag=True
                numflag = False
                if newel!="":
                    new.add(int(newel))
                newel = ""

        if newel != "":
            new.add(int(newel))
        return len(new)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna