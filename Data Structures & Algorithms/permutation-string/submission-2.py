class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size = len(s1)
        c1 = Counter(s1)
        for i in range(len(s2)-size+1):
            if c1 == Counter(s2[i:i+size]):
                return True
        return False