class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        res = max(piles)
        low, high = 1,res
        while low <= high:
            mid = low+ int((high-low)/2)
            hours = 0
            for i in piles:
                hours += math.ceil(i / mid) if i > mid else 1
            if hours <= h:
                res = mid
                high = mid-1
            else:
                low = mid+1
        return res