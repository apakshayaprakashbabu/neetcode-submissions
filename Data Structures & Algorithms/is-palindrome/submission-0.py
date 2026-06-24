class Solution:
    def isPalindrome(self, s: str) -> bool:
        s= s.lower()
        m=""
        for i in s:
            if i.isalnum() :
               m+=i
        if m[::-1]==m:
           return True 
        else:
           return False