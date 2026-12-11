class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        t = temperatures
        stack = []
        result = [0] * len(t)
        i = len(t) - 1
        while i >= 0:
            if stack:
                if t[i] >= t[stack[-1]]:
                    while stack and t[i] >= t[stack[-1]]:
                        stack.pop()
                result[i] = stack[-1] - i if stack else result[i]
            stack.append(i)
            i-=1
        return result 