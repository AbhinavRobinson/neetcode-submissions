class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            res += chr(len(i))+i
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        while len(s) > 0:
            res.append(s[1:ord(s[0])+1])
            s = s[ord(s[0])+1::]
        return res