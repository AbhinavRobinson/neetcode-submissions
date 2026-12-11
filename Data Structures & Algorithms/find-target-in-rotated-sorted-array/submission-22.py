class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0,len(nums)-1
        while lo < hi:
            mid = (lo+hi) // 2
            if nums[mid] < nums[hi]:
                hi = mid
            else:
                lo = mid+1
        
        hi = len(nums)-1
        if target > nums[hi]:
            hi = lo-1
            lo = 0
        while lo < hi:
            mid = (lo+hi) // 2
            if nums[mid] < target:
                lo = mid+1
            else:
                hi = mid
        if nums[lo] == target:
            return lo
        return -1