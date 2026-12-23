from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        deq = deque()
        output = []

        L = 0
        for R in range(len(nums)):
            while len(deq) > 0 and nums[R] > nums[deq[-1]]:
                deq.pop()
            deq.append(R)
            if R >= k-1:
                output.append(nums[deq[0]])
                L+=1
                while len(deq) > 0 and L > deq[0]:
                    deq.popleft()
            #print(deq)
        return output




        