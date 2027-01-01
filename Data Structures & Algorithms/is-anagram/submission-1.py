class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hash = {}
        hashv2 = {}
        for c in s:
            if c not in hash:
                hash[c] = 1
            else:
                hash[c] += 1

        for r in t:
            if r not in hashv2:
                hashv2[r] = 1
            else:
                hashv2[r] += 1

        if hash == hashv2:
            return True
        
        return False