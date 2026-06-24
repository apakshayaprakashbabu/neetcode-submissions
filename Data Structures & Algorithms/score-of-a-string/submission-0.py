class Solution:
    def scoreOfString(self, s: str) -> int:
        diff=0
        su=0
        n=len(s)
        for i in range(0,n-1):
               diff=abs(ord(s[i])-ord(s[i+1]))
               su+=diff
        return su