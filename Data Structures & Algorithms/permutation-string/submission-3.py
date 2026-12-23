class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False

        # letters = "abcdefghijklmnopqrstuvwxyz"
        # ld = {}
        # for i in range(len(letters)):
        #     ld[letters[i]]= i
        
        s1arr = [0]*26
        for l in s1:
            s1arr[ord(l)-ord('a')]+=1

        s2arr = [0]*26

        for i in range(len(s1)):
            s2arr[ord(s2[i])-ord('a')]+= 1

        for R in range(len(s1),len(s2)):
            if s1arr == s2arr:
                return True
            s2arr[ord(s2[R])-ord('a')] += 1
            s2arr[ord(s2[R-len(s1)])-ord('a')] -= 1
        if s1arr == s2arr:
            return True
        return False




        