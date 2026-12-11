class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        group_map = defaultdict(list)
        for word in strs:
            char_counts = [0]*26
            for char in word:
                char_counts[ord(char)-ord('a')]+=1
            group_map[tuple(char_counts)].append(word)
        return list(group_map.values())