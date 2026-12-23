from collections import deque
class MinStack:

    def __init__(self):
        self.deq = deque()
        

    def push(self, val: int) -> None:
        self.deq.append(val)
        

    def pop(self) -> None:
        self.deq.pop()
        

    def top(self) -> int:
        return self.deq[-1]
        

    def getMin(self) -> int:
        return min(self.deq)
        
