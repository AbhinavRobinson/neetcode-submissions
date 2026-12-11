class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            if tuple(count) in m:
                m[tuple(count)].append(s)
            else:
                m[tuple(count)] = [s]
        return m.values()