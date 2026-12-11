class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded+=str(len(word))+'%'+word
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            if s[i].isdigit():
                key = s[i:].find('%')
                v = int(s[i:i+key])
                decoded.append(s[i+key+1:i+v+key+1])
                i+=v+1+key
            else:
                print("BAD ENCODED:", s, s[i], i)
                break
        return decoded
        