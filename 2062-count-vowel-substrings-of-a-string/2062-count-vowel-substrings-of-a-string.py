class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        res = 0
        n = len(word)
        for i in range(n):
            for j in range(i+1,n+1):
                if 'a' in word[i:j] and 'e' in word[i:j] and 'i' in word[i:j] and 'o' in word[i:j] and 'u' in word[i:j] and 'b' not in word[i:j] and 'c' not in word[i:j] and 'd' not in word[i:j] and 'f' not in word[i:j] and 'g' not in word[i:j] and 'h' not in word[i:j] and 'j' not in word[i:j] and 'k' not in word[i:j] and 'l' not in word[i:j] and 'm' not in word[i:j] and 'n' not in word[i:j] and 'p' not in word[i:j] and 'q' not in word[i:j] and 'r' not in word[i:j] and 's' not in word[i:j] and 't' not in word[i:j] and 'v' not in word[i:j] and 'y' not in word[i:j] and 'w' not in word[i:j] and 'x' not in word[i:j] and 'z' not in word[i:j]:
                        res+=1
        return res


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna