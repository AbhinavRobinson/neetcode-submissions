class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pair = {
            ']':'[',
            ')':'(',
            '}':'{'
        }
        for sym in s:
            if sym in ['(', '[', '{']:
                stack.append(sym)
            else:
                if not stack or stack[-1]!=pair[sym]:
                    return False
                stack.pop()
        return len(stack) == 0