class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        start, end = map(set,zip(*paths))
        destination = (end - start).pop()
        return destination

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna