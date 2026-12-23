class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        longestseqlen=0
        currseqlen=0

        for num in nums:
            if (num-1) not in numset:
                currseqlen=1
                nextnum = num + 1
                while nextnum in numset:
                    currseqlen+=1
                    nextnum += 1
                longestseqlen = max(currseqlen,longestseqlen)
        return longestseqlen

            

        