class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a=set(s)
        b=set(t)
        c={}
        c1={}
        if len(s)!=len(t):
            return False
        if len(a)!=len(b):
            return False
        for i in s:
            c[i]= s.count(i)
        for j in t:
            c1[j]= t.count(j)
        if c==c1:
            return True
        else:
            return False