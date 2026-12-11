class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ns = set()
        for i in nums:
            if i in ns:
                return True
            ns.add(i)
        return False