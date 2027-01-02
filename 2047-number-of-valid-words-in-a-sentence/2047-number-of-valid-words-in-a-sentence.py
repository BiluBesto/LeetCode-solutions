class Solution:
    def countValidWords(self, sentence: str) -> int:
        tokens = sentence.split(" ")
        print(tokens)
        res =0 
        for word in tokens:
            if len(word)==0:
                continue
            flag = True
            countHyp = 0
            countSpec = 0
            for i,v in enumerate(word):
                if v.isalpha():
                    continue
                if v.isdigit():
                    flag = False
                    break
                if v in ['.',',','!']:
                    if countSpec<1 and i==len(word)-1:
                        countSpec+=1
                        continue
                    else:
                        flag=False
                        break
                if v == "-":
                    if countHyp<1 and i!=len(word)-1 and word[i+1].isalpha() and i>0 and word[i-1].isalpha():
                        countHyp += 1
                        continue
                    else:
                        flag=False
                        break
                flag = False
                break


            if flag:
                res+=1
                
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna