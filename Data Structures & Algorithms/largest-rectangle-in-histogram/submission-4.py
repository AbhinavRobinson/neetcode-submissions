class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_r, stack = 0,[]
        for i,v in enumerate(heights):
            start = i
            while stack and v < stack[-1][1]:
                ci,cv = stack.pop()
                max_r = max(max_r, cv*(i-ci))
                start = ci
            stack.append((start,v))
        for i,v in stack:
            max_r = max(max_r, v*(len(heights)-i))
        return max_r