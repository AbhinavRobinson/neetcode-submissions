class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        hm,hm2 = {},{}
        for i in range(len(s)):
            if s[i] in hm:
                hm[s[i]] += 1
            else:
                hm[s[i]] = 1
            if t[i] in hm2:
                hm2[t[i]] += 1
            else:
                hm2[t[i]] = 1
        return hm == hm2
        