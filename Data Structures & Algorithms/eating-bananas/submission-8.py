class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 0, max(piles)
        while lo < hi:
            mid = (lo+hi) // 2
            if mid == 0:
                return 1
            r = sum([math.ceil(i/mid) if i > mid else 1 for i in piles])
            if r <= h:
                hi = mid
            else:
                lo = mid+1
        return lo