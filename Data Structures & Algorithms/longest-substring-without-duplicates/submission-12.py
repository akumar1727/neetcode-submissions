class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #sliding window
        #dict
        #when u find the repeated character, move the left pointer to the right of it
        #recompute max
        if len(s)==0:
            return 0
        
        L = 0
        dic = {}
        output = 0
        curr = 0
        for R in range(len(s)):
            if s[R] not in dic:
                dic[s[R]] = R
            else:
                if dic[s[R]] >= L:
                    L = dic[s[R]]+1
                dic[s[R]] = R
            output = max(output,R-L+1)
                    
        
        return output





        
        