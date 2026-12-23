class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1,2,4,6]

        # left to right [1,2,8,48]
        # right to left [48,48,24,6]

        #48 = (48*1)/1
        #24= (24*2)/2
        #12= (6*8)/4
        # 8 = (8*6)/6

        lefttoright=[0]*len(nums)
        lefttoright[0]=nums[0]
        for i in range(1,len(nums)):
            lefttoright[i]=lefttoright[i-1]*nums[i]
        
        righttoleft = [0]*len(nums)
        righttoleft[len(nums)-1] = nums[len(nums)-1]
        for i in range(len(nums)-2,-1,-1):
            righttoleft[i]=righttoleft[i+1]*nums[i]
        
        #print(lefttoright,righttoleft)
        
        prodarr = [0]*len(nums)
        for i in range(len(nums)):
            if i == 0:
                prodarr[0] = righttoleft[1]
            elif i == len(nums)-1:
                prodarr[len(nums)-1] = lefttoright[len(nums)-2]
            else:
                prodarr[i] = lefttoright[i-1]*righttoleft[i+1]
        return prodarr

        



        