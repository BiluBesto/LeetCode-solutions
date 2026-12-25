class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        words = sentence.split()
        flag = 0
        for i,val in enumerate(words):
            if len(val)<len(searchWord):
                continue
            else:
                for k in range(len(searchWord)):
                    if val[k] == searchWord[k]:
                        flag = 1
                        continue
                    flag = 0
                    break
                if flag:
                    return i+1
        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna