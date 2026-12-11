class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        t = temperatures
        stack = []
        result = [0] * len(t)
        i = len(t) - 1
        while i >= 0:
            if not stack:
                stack.append(i)
                i-=1
            else:
                if t[i] < t[stack[-1]]:
                    result[i] = stack[-1] - i
                else:
                    while stack and t[i] >= t[stack[-1]]:
                        stack.pop()
                    if stack:
                        result[i] = stack[-1] - i
                stack.append(i)
                i-=1
        return result 