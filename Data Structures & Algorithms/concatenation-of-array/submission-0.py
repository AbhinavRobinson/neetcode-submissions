class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        twice = [0]*(n*2)
        for i in range(n):
            twice[i]=twice[i+n]=nums[i]
        return twice