class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p1 = [1 for i in range(len(nums))]
        for i in range(1,len(nums)):
            p1[i] = nums[i-1] * p1[i-1]
        p2 = [1 for i in range(len(nums))]
        for i in range(len(nums)-2, -1, -1):
            p2[i] = nums[i+1] * p2[i+1]
        return [p1[i]*p2[i] for i in range(len(nums))]
        