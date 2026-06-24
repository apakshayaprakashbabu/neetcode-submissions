class Solution:
    def countSeniors(self, details: List[str]) -> int:
        j=0
        for i in range(0,len(details)):
                if details[i][11:13]>"60" and len(details[i])==15 :
                    j+=1
        return j