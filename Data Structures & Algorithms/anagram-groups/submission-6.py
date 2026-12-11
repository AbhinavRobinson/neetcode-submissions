class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        group_map = defaultdict(list)
        for word in strs:
            group_map[''.join(sorted(word))].append(word)
        return list(group_map.values())