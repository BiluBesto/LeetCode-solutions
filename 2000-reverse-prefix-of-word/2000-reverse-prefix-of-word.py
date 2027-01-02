class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        index = -1
        for i,v in enumerate(word):
            if v == ch:
                index = i
                break
        print(index)
        trueword = word[index:0:-1] + word[0] + word[index+1:]
        return word if index==-1 else  trueword

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna