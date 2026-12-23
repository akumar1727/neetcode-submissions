class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        # -4,-1,-1,0,1,2
        #print(nums)
        output = []
        p0=0

        while p0 < len(nums)-1:
            if p0 > 0 and nums[p0] == nums[p0-1]:
                p0+=1
                continue

            p1 = p0+1
            p2 = len(nums)-1
            target = nums[p0]*(-1)
            while p1<p2:
                # if p1 == p0:
                #     p1+=1
                #     continue
                # elif p2 == p0:
                #     p2 -=1
                #     continue
                # elif p1 > 0 and nums[p1] == nums[p1-1]:
                #     p1+=1
                #     continue
                # elif p2 < len(nums)-1 and nums[p2] == nums[p2+1]:
                #     p2-=1
                #     continue
                if nums[p1] +nums[p2] < target:
                    p1+=1
                elif nums[p1] + nums[p2] > target:
                    p2-=1
                elif nums[p1] + nums[p2] == target:
                    output.append([nums[p0],nums[p1],nums[p2]])
                    p2-=1
                    p1+=1
                    while p1 > 0 and nums[p1] == nums[p1-1] and p1<p2:
                        p1 +=1
                    while p2 < len(nums)-1 and nums[p2] == nums[p2+1] and p2>p1:
                        p2-=1

            p0+=1
            
        
        return output

                


        