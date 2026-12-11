class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        from collections import defaultdict
        counts = defaultdict(int)
        for i in s:
            counts[i]+=1
        for j in t:
            counts[j]-=1
        for i in counts:
            if counts[i]!=0:
                return False
        return True