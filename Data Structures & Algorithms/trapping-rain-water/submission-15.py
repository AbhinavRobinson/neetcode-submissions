class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0,1
        length = len(height)
        maxArea = 0
        while left < length-1:
            if height[left+1] >= height[left]:
                left+=1
            else:
                right = left+1
                underwater = 0
                localMax = 0
                while right < length-1 and height[right] < height[left]:
                    area = (min(height[left],height[right]) * (right-left-1)) - underwater
                    localMax = max(localMax, area)
                    underwater+=height[right]
                    right+=1
                localLeft = left
                while localLeft < right:
                    area = (min(height[localLeft],height[right]) * (right-localLeft-1)) - underwater
                    localMax = max(localMax, area)
                    localLeft+=1
                    underwater-=height[localLeft]
                if localMax > 0:
                    maxArea+=localMax
                    left = right
                else:
                    left+=1
        return maxArea