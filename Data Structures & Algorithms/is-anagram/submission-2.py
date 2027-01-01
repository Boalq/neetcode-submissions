class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hashS, hashT = {}, {}

        for c in range(len(s)):
            hashS[s[c]] = 1 + hashS.get(s[c], 0)
            hashT[t[c]] = 1 + hashT.get(t[c], 0)

        for i in hashS:
            if hashS[i] != hashT.get(i, 0):
                return False
        
        return True