class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False
        stack = []
        start = set(['(', '{', '['])
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        for i in s:
            if i in start:
                stack.append(i)
            else:
                if len(stack) == 0 or pairs[i] != stack[-1]:
                    return False
                stack.pop()
        return len(stack) == 0