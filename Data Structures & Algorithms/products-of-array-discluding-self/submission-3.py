class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        size=len(nums)
        out = [1]*size
        pre = 1
        for i in range(size):
            out[i] *= pre
            pre *= nums[i]
        post = 1
        for i in range(size - 1, -1, -1):
            out[i] *= post
            post   *= nums[i]
        return out