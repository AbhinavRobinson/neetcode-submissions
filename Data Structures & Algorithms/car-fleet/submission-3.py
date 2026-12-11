
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        data = sorted([[position[i], (target - position[i]) / speed[i]] for i in range(len(position))])
        stack = []
        i = len(position) - 1
        result = []
        while i >= 0:
            if not stack:
                stack.append(data[i])
            else:
                if data[i][1] <= stack[-1][1]:
                    data[i][1] = stack[-1][1]
                    stack.append(data[i])
                else:
                    toAppend = []
                    while stack:
                        toAppend.append(stack.pop()) 
                    stack.append(data[i])
                    result.append(toAppend)
            i-=1
        if stack:
            result.append(stack)
        return len(result)