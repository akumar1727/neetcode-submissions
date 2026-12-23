class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # nums.sort()
        # # -4,-1,-1,0,1,2
        # print(nums)
        # output = []

        # for p0 in range(len(nums)-1):
        #     p1 = p0+1
        #     p2 = len(nums)-1
        #     target = nums[p0]*(-1)
        #     while p1<p2:
        #         # if p1 == p0:
        #         #     p1+=1
        #         #     continue
        #         # elif p2 == p0:
        #         #     p2 -=1
        #         #     continue
        #         # elif p1 > 0 and nums[p1] == nums[p1-1]:
        #         #     p1+=1
        #         #     continue
        #         # elif p2 < len(nums)-1 and nums[p2] == nums[p2+1]:
        #         #     p2-=1
        #         #     continue
        #         if nums[p1] +nums[p2] < target:
        #             p1+=1
        #         elif nums[p1] + nums[p2] > target:
        #             p2-=1
        #         elif nums[p1] + nums[p2] == target:
        #             output.append([nums[p0],nums[p1],nums[p2]])
        #             p2-=1
        #             p1+=1
            
        
        # return output

        nums.sort()
        # -4,-1,-1,0,1,2
        #print(nums)
        output = set()

        for p0 in range(len(nums)):
            p1 = 0
            p2 = len(nums)-1
            target = nums[p0]*(-1)
            while p1<p2:
                if p1 == p0:
                    p1+=1
                    continue
                elif p2 == p0:
                    p2 -=1
                    continue
                if nums[p1] +nums[p2] < target:
                    p1+=1
                elif nums[p1] + nums[p2] > target:
                    p2-=1
                elif nums[p1] + nums[p2] == target:
                    output.add(tuple(sorted([nums[p0],nums[p1],nums[p2]])))
                    p2-=1
                    p1+=1
            
        
        return [list(tup) for tup in list(output)]

                


        