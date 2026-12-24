from collections import deque
import heapq
class MinStack:

    def __init__(self):
        self.deq = deque()
        self.minstack = deque()
        

    def push(self, val: int) -> None:
        self.deq.append(val)
        if len(self.minstack)==0:
            self.minstack.append(val)
        else:
            self.minstack.append(min(val,self.minstack[-1]))
        
        

    def pop(self) -> None:
        self.deq.pop()
        self.minstack.pop()
        

    def top(self) -> int:
        return self.deq[-1]
        

    def getMin(self) -> int:
        return self.minstack[-1]
        
