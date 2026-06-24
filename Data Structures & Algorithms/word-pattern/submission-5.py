class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
     s= s.split(" ")  
     wordTocharacter={}
     characterToword={}
     if len(s)!=len(pattern):
        return False
     for w,c in zip(s,pattern):
        if w in wordTocharacter and wordTocharacter[w]!=c:
            return False
        if c in characterToword and characterToword[c]!=w:
            return False
        wordTocharacter[w]=c
        characterToword[c]=w
     return True

        