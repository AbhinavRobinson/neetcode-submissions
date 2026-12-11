class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uNums = set(nums)
        longest = 0
        for num in uNums:
            if not (num - 1) in uNums:
                slen = 1
                while (num + slen) in uNums:
                    slen+=1
                longest = max(longest, slen)
        return longest