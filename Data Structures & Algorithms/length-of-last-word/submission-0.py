class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s.strip()
        s=s[::-1]
        j=0
        for i in s:
            if i==" " :
               break
            else:
               j+=1
        return j
