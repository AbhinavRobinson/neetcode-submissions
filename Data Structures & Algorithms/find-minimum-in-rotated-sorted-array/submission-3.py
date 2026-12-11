class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        if nums[left] < nums[right] or len(nums) < 2:
            return nums[left] 
        while left <= right:
            mid = left + int((right-left) / 2)
            if nums[left] < nums[right]:
                return nums[left]
            elif nums[left] > nums[mid]:
                right = mid
            else:
                left = mid+1
        return nums[right]