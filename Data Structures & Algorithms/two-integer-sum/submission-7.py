class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hmap = {}
        for i,v in enumerate(nums):
            check = target - v
            if check in hmap:
                return [hmap[check], i]
            hmap[v]=i
        return []