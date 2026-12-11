class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_r = 0
        level = min(heights)
        max_h = max(heights)
        while level <= max_h:
            curr = []
            for i in heights:
                if level <= i:
                    curr.append(i)
                elif curr:
                    max_r = max(max_r, (len(curr) * level))
                    curr = []
            if curr:
                max_r = max(max_r, len(curr) * level)
            level += 1
        return max_r