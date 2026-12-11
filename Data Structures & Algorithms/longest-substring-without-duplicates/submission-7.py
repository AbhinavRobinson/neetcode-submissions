class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) < 1:
            return 0
        prev,res = {},1
        l,r = 0,0
        while r < len(s):
            if s[r] in prev and l <= prev[s[r]]:
                l = prev[s[r]]+1
            prev[s[r]] = r
            res = max(res, r-l+1)
            r+=1
        return res