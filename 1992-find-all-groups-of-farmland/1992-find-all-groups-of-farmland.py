class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        flag = True
        for i in range(len(land)):
            if 1 in land[i]:
                flag = False
                break
            flag = True
        if flag:
            return []
            
        ans = []
        #Narrowing down the range is the concept
        for i in range(len(land)):
            for j in range(len(land[0])):
                if land[i][j] == 0:
                    continue
                #Dealing with the 1's 
                #Check dupe
                if (j-1>=0 and land[i][j-1] == 1) or (i-1>=0 and land[i-1][j] == 1):
                    continue
                r = 1
                c = 1
                rc = True
                cc = True
                while rc or cc:
                    if rc and (i+r<len(land) and land[i+r][j]) == 1:
                        r+=1
                    else:
                        rc = False
                    if cc and (j+c<len(land[0]) and land[i][j+c]) == 1:
                        c+=1
                    else:
                        cc = False
                r1,c1 = i,j
                r2,c2 = i+r-1 , j+c-1
                ans.append([r1,c1,r2,c2])
        return ans
                

                    


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna