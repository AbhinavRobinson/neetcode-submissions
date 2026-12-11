class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = {}
        for i,v in enumerate(nums):
            if pairs.get(target-v, -1) != -1:
                return [pairs.get(target-v, -1), i]
            pairs[v] = i
        return []