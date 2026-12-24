class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        #logic
        #iterate left to right
        #add first element to stack
        #for every height, empty out stack until the its empty or the height of popped element is greater than or equal to current height
        #reasoning: if its less, there can be a bigger area later on for that height
        #if its more, thats the max area for its height right now
        #compute area 
        #append to the stack the index of last element popped and current height
        #at end, its like the height is zero
        stack = []
        heights.append(0)
        output = 0
        for i in range(len(heights)):
            #print(stack)
            if len(stack) == 0:
                stack.append((i,heights[i]))
            else:
                last = (i,heights[i])
                while len(stack) and stack[-1][1]>= heights[i]:
                    last = stack.pop()
                    output = max(output, last[1]*(i-last[0]))
                stack.append((last[0],heights[i]))
        
        return output


        