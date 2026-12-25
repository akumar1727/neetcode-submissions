from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #R = ceil(max(piles)/(h/len(piles)))
        R=max(piles)
        L = 1
        output = 2**31-1

        while L<=R:
            mid = ((R-L)//2)+L
            hours = 0
            for i in piles:
                hours += ceil(i/mid)
                if hours > h:
                    break
            if hours > h:
                L=mid+1
            elif hours <= h:
                output = min(output,mid)
                R = mid-1
            else:
                break
        #print(L,mid,R)
        return L
        # while hours > h:
        #     mid += 1
        #     hours = 0
        #     for i in piles:
        #         hours += ceil(i/mid)
        
        # output=mid
        # while hours <= h and mid>1:
        #     output = mid
        #     mid -= 1
        #     hours = 0
        #     for i in piles:
        #         hours += ceil(i/mid)
        #return output




        