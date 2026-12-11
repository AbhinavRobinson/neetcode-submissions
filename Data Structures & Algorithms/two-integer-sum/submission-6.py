class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        from collections import defaultdict
        hmap = defaultdict(list)
        for i,v in enumerate(nums):
            hmap[v].append(i)
        for i in nums:
            check = target - i
            if check in hmap:
                if check == i:
                    if len(hmap[check])==1:
                        continue
                    return hmap[i][:2]
                x = hmap[check][0]
                y = hmap[i][0]
                return sorted([x,y])
        return []