class Solution:
    def average(self, salary: list[int]) -> float:
        modifiedsalary = []
        maxv = max(salary)
        minv = min(salary)
        for i in salary:
            if i!=maxv and i!=minv:
                modifiedsalary.append(i)
        return sum(modifiedsalary)/len(modifiedsalary)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna