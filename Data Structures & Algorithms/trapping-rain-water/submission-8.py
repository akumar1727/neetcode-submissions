class Solution:
    def trap(self, height: List[int]) -> int:
        # leftmaxarr = [0]*len(height)
        # leftmaxarr[0]=height[0]
        # rightmaxarr = [0]*len(height)
        # rightmaxarr[len(height)-1]=height[-1]
        # for i in range(1,len(height)):
        #     leftmaxarr[i] = max(leftmaxarr[i-1],height[i])
        
        # for i in range(len(height)-2,-1,-1):
        #     rightmaxarr[i] = max(rightmaxarr[i+1],height[i])
        
        # rainwater = [0]*len(height)
        # for i in range(1,len(height)-1):
        #     rainwater[i] = max(min(leftmaxarr[i-1],rightmaxarr[i+1])-height[i],0)
        
        # #print(leftmaxarr,rightmaxarr,rainwater)
        
        # return(sum(rainwater))
        # if len(height)<3:
        #     return 0
        # output = [0]*len(height)
        # output[0]=height[0]
        # for i in range(1,len(height)):
        #     output[i] = max(output[i-1],height[i])

        # #print(output)
        # #print(height)
        
        # for i in range(len(height)-2,0,-1):
        #     output[i] = max(min(output[i-1],height[i+1])-height[i],0)
        #     height[i] = max(height[i+1],height[i])
        
        # #print((output))
        # return sum(output)-output[0] - output[-1]

        left = 0
        right = len(height)-1
        leftMax=height[0]
        rightMax = height[len(height)-1]
        output = 0

        while left<right:
            
            if height[left]< height[right]:
                
                left+=1
                output+=max(min(leftMax,rightMax)-height[left],0)
                leftMax = max(leftMax, height[left])
            else:
                
                right-=1
                output+=max(min(leftMax,rightMax)-height[right],0)
                rightMax= max(rightMax, height[right])
        return output
        





        

        