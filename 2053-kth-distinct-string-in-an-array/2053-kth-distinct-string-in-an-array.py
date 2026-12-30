class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hashTable=  {}
        for i in arr:
            if i not in hashTable.keys():
                hashTable[i] = 1
            else:
                hashTable[i]+=1
        ct = 0
        for i in arr:
            if hashTable[i]==1:
                ct+=1
            if ct == k:
                return i
        return ""
            

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna