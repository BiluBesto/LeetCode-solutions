class Solution:
    def sortSentence(self, s: str) -> str:
        vals = s.split(" ")
        ranked = [""]*len(vals)
        for i,val in enumerate(vals):
            ranked[int(val[-1])-1] = val[0:len(val)-1]
        return " ".join(map(str,ranked))


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna