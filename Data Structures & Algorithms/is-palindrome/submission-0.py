class Solution:
    def isPalindrome(self, s: str) -> bool:
        f = ''.join([i.lower() if i.isalnum() else '' for i in s])
        i = 0
        j = len(f) - 1
        while i < j:
            if f[i] != f[j]:
                return False
            i+=1
            j-=1
        return True 