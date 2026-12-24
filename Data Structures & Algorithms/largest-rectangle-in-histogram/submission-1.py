class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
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


        