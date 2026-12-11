class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            print(stack)
            if i == '+':
                result = 0
                first = None
                second = None
                for i in range(2):
                    if first is None:
                        first = stack.pop()
                    else:
                        second = stack.pop()
                stack.append(second+first)
            elif i == '-':
                result = 0
                first = None
                second = None
                for i in range(2):
                    if first is None:
                        first = stack.pop()
                    else:
                        second = stack.pop()
                stack.append(second-first)
            elif i == '*':
                result = 0
                first = None
                second = None
                for i in range(2):
                    if first is None:
                        first = stack.pop()
                    else:
                        second = stack.pop()
                stack.append(second*first)
            elif i == '/':
                result = 0
                first = None
                second = None
                for i in range(2):
                    if first is None:
                        first = stack.pop()
                    else:
                        second = stack.pop()
                stack.append(int(second/first))
            else:
                stack.append(int(i))
        return stack[-1]