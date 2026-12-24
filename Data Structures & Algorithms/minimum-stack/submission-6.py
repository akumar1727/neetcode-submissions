class MinStack:

    def __init__(self):
        self.stack = []
        self.minn = 2**31-1

    def push(self, val: int) -> None:
        if len(self.stack) == 0:
            self.stack.append(0)
            self.minn = val
        else:
            self.stack.append(val-self.minn)
            if val < self.minn:
                self.minn = val
        

    def pop(self) -> None:
        if self.stack[-1] < 0:
            self.minn -= self.stack[-1]
            self.stack.pop()
        else:
            self.stack.pop()
        

    def top(self) -> int:
        if self.stack[-1] < 0:
            return self.minn
        else:
            return self.minn + self.stack[-1]

        

    def getMin(self) -> int:
        return self.minn
        
