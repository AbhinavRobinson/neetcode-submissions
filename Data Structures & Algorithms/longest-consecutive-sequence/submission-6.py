class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_count = 0
        num_set = set(nums)
        for num in num_set:
            if not num-1 in num_set:
                count = 1
                while num+count in num_set:
                    count+=1
                max_count = max(count, max_count)
        return max_count