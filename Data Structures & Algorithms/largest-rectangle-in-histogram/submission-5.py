class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_size = 0

        for i,h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx,height = stack.pop()
                max_size = max(max_size, height * (i-idx))
                start = idx
            stack.append((start,h))
        
        for idx, height in stack:
            max_size = max(max_size, height * (len(heights)-idx))
        return max_size