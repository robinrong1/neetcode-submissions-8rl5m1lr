class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freqs = {}
        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            freqs[s[i]] = 1 + freqs.get(s[i], 0)
        
        for j in range(len(t)):
            if t[j] not in freqs:
                return False
            else:
                freqs[t[j]] -=1
            
        for leter in freqs:
            if freqs[leter] != 0:
                return False
        return True