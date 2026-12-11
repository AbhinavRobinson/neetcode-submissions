class MinStack:

    def __init__(self):
        self.stack = []
        self.s2 = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.s2) == 0:
            self.s2.append(val)
        else:
            if self.s2[-1] >= val:
                self.s2.append(val)

    def pop(self) -> None:
        if self.s2[-1] == self.stack[-1]:
            self.s2.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.s2[-1]
