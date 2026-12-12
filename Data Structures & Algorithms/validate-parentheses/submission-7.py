class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ']':'[',
            ')':'(',
            '}':'{'
        }
        for char in s:
            if char in '{([':
                stack.append(char)
            elif char not in pairs or len(stack)==0 or stack.pop()!=pairs[char]:
                return False
        return not stack