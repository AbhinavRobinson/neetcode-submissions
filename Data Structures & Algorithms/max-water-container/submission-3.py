class Solution:
    def maxArea(self, heights: List[int]) -> int:
        h = heights
        max_area = 0
        i,j = 0, len(h)-1
        while i < j :
            max_area = max(max_area, min(h[i], h[j])*(j-i))
            if h[i] <= h[j]: i+=1
            else: j-=1
        return max_area