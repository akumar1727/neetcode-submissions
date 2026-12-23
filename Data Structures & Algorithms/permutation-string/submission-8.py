class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False

        # letters = "abcdefghijklmnopqrstuvwxyz"
        # ld = {}
        # for i in range(len(letters)):
        #     ld[letters[i]]= i
        matches = 26
        s1arr = [0]*26
        s2arr = [0]*26
        for l in s1:
            if s1arr[ord(l)-ord('a')] == s2arr[ord(l)-ord('a')]:
                matches -= 1
            s1arr[ord(l)-ord('a')]+=1
            if s1arr[ord(l)-ord('a')] == s2arr[ord(l)-ord('a')]:
                matches += 1

        

        for i in range(len(s1)):
            if s2arr[ord(s2[i])-ord('a')] == s1arr[ord(s2[i])-ord('a')]:
                matches -= 1
            s2arr[ord(s2[i])-ord('a')]+= 1
            if s2arr[ord(s2[i])-ord('a')] == s1arr[ord(s2[i])-ord('a')]:
                matches += 1

        for R in range(len(s1),len(s2)):
            #print(matches)
            if matches == 26:
                return True
            if s2arr[ord(s2[R])-ord('a')] == s1arr[ord(s2[R])-ord('a')]:
                matches -= 1
            s2arr[ord(s2[R])-ord('a')] += 1
            if s2arr[ord(s2[R])-ord('a')] == s1arr[ord(s2[R])-ord('a')]:
                matches += 1
            
            if s2arr[ord(s2[R-len(s1)])-ord('a')] == s1arr[ord(s2[R-len(s1)])-ord('a')]:
                matches -= 1

            s2arr[ord(s2[R-len(s1)])-ord('a')] -= 1
            if s2arr[ord(s2[R-len(s1)])-ord('a')] == s1arr[ord(s2[R-len(s1)])-ord('a')]:
                matches += 1
        if matches ==  26:
            return True
        return False




        