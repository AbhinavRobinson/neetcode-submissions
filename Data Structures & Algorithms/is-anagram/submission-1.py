class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        m = {}
        for i in s:
            if i in m:
                m[i] += 1
            else:
                m[i] = 1
        
        for j in t:
            if j in m:
                if m[j] == 0:
                    return False
                m[j] -= 1
            else:
                return False
        return True
        