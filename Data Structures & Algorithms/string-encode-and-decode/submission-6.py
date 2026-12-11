class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded+=str(len(word))+'%'+word
        return encoded

    def decode(self, s: str) -> List[str]:
        i,decoded = 0,[]
        while i < len(s):
            key = s.find('%', i)
            length = int(s[i:key])
            i = key+1
            decoded.append(s[i:i+length])
            i+=length
        return decoded
        