class Solution:
    def ng(self, a: str, b: str) -> bool:
        if(len(a) != len(b)):
            return False
        m = {}
        for i in a:
            if i in m:
                m[i] += 1
            else:
                m[i] = 1
        for j in b:
            if j in m:
                if m[j] == 0:
                    return False
                m[j] -= 1
            else:
                return False
        return True

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        gng = [[strs[0]]]
        for i in strs[1:]:
            appended = False
            for j in gng:
                if self.ng(i, j[0]):
                    appended = True
                    j.append(i)
                    break
            if not appended:
                gng.append([i])
        return gng