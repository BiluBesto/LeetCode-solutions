class Solution:
    def minMaxGame(self, nums: list[int]) -> int:
        curArr = nums.copy()
        while len(curArr)!=1:
            updatedArr = []
            k = 0
            for i in range(0,len(curArr),2):
                if k%2 == 0:
                    updatedArr.append(min(curArr[i],curArr[i+1]))
                else:
                    updatedArr.append(max(curArr[i],curArr[i+1]))
                k+=1
            curArr = updatedArr.copy()
        return curArr[0]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna