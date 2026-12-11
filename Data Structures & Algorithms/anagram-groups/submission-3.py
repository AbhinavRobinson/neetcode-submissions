class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def isAnagram(a, b):
            return Counter(a) == Counter(b)
        anagrams = {}
        for word in strs:
            found = False
            for key in anagrams:
                if isAnagram(key, word):
                    anagrams[key].append(word)
                    found = True
                    break
            if not found:
                anagrams[word] = [word]
        return anagrams.values()