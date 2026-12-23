import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #heap of the window
        #find max
        #if L+1 gets rid of max, new max is pop of heap given that its in dict of current window
        #if L+1 does not get rid of max, continue
        #remove L+1 from windowdict
        # add whats in R+1 to the heap
        # add R+1 to windowdict

        # Duplicates allowed (e.g., [5, 2, 5] ->)

        if k==1:
            return nums
        if k == len(nums):
            return [max(nums)]
        
        maxheap = nums[0:k]
        heapq.heapify_max(maxheap)
        #print(maxheap)
        windict = {}
        for i in maxheap:
            if i not in windict:
                windict[i] = 1
            else:
                windict[i] += 1
        #print(windict)
        
        L = 0
        currMax = heapq.heappop_max(maxheap)
        #print(currMax)
        output = []
        output.append(currMax)
        for R in range(k,len(nums)):
            #print(maxheap,windict,nums[L:R+1],currMax)
            windict[nums[L]] -= 1
            if nums[L] == currMax:
                currMax = heapq.heappop_max(maxheap)
                while currMax not in windict or windict[currMax] == 0 and len(maxheap)>0:
                    currMax = heapq.heappop_max(maxheap)
            #print(nums[L])
            
            L+=1
            if nums[R] > currMax:
                currMax = nums[R]
            else:
                heapq.heappush_max(maxheap,nums[R])
            if nums[R] not in windict:
                windict[nums[R]]=1
            else:
                windict[nums[R]]+=1
            output.append(currMax)
        return output           









        