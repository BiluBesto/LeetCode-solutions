class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        splitup = [sentence.split(" ") for sentence in sentences]
        counts = [len(s) for s in splitup]
        return max(counts)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna