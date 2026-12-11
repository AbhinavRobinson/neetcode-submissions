class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        group_map = defaultdict(list)
        for word in strs:
            group_map[''.join(sorted(word))].append(word)
        groups = []
        for group in group_map:
            groups.append(group_map[group])
        return groups