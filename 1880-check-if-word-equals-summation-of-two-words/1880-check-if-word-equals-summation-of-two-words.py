class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        mappings = {'a':'0','b':'1','c':'2','d':'3','e':'4','f':'5','g':'6','h':'7','i':'8','j':'9'}
        val1 = ""
        for i in firstWord:
            val1+=mappings[i]
        val2 = ""
        for i in secondWord:
            val2+=mappings[i]
        valt = ""
        for i in targetWord:
            valt += mappings[i]
        actValt = int(valt)
        actVal1 = int(val1)
        actVal2 = int(val2)
        return actVal1+actVal2 == actValt

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna