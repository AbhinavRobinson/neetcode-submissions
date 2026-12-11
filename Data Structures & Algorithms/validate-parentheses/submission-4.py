class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        for i in s:
            if i in pairs:
                if not stack or pairs[i] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(i)
        return False if stack else True