class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        from collections import defaultdict
        counts = defaultdict(int)
        for i in s:
            counts[i]+=1
        for j in t:
            if j not in counts:
                return False
            counts[j]-=1
            if counts[j]<0:
                return False
        for i in counts:
            if counts[i]>0:
                return False
        return True