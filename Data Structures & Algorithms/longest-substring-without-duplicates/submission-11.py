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
            #print(L,s[L],R, s[R], dic, curr, output )
            if s[R] not in dic:
                dic[s[R]] = R
                #curr += 1
            else:
                if dic[s[R]] >= L:
                    L = dic[s[R]]+1
                    dic[s[R]] = R
                    
                    #curr = R-L+1
                else:
                    dic[s[R]] = R
                    #curr+=1
            output = max(output,R-L+1)
                    
        
        return output





        
        