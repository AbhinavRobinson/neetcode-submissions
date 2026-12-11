class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        freq_map = {}
        max_p = 0
        nums.sort()

        for num in nums:
            if num-1 in freq_map:
                freq_map[num]=freq_map.get(num-1,0)+1
            else:
                freq_map[num] = 1
            if freq_map[num] > max_p:
                    max_p = freq_map[num]
        return max_p