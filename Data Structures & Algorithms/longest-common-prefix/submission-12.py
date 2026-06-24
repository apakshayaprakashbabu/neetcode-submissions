class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return str(strs[0])
        else:
             k=strs[0]
             l=len(k)
             strs.pop(0)
             s=len(strs)
             a=""
             for i in range(0,l):
                flag=0
                for j in range(0,s):
                    if len(strs[j])<=i:
                        return a
                    else:
                       if k[i]==strs[j][i]:
                          flag +=1
                          if flag == s:
                             a+=k[i]
                       else:
                          if a == "" :
                             return ""
                          else:
                            return a
             return a
            
