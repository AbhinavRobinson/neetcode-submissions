class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        i = len(temperatures) - 1
        result = [0] * (i+1)
        while i >= 0:
            if stack:
                if temperatures[i] >= temperatures[stack[-1]]:
                    while stack and temperatures[i] >= temperatures[stack[-1]]:
                        stack.pop()
                result[i] = stack[-1] - i if stack else result[i]
            stack.append(i)
            i-=1
        return result 