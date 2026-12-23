class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tarr = [0]*128
        sarr = [0]*128
        for i in t:
            tarr[ord(i)]+= 1
        
        matches = 0
        tset = set(list(t))
        #print(tset,len(tset))
        minn = 10000000000
        output = ""
        finalR = 0
        finalL = 0
        L = 0
        for R in range(len(s)+1):
            if matches < len(tset) and R<len(s):
                rschar = s[R]
                sarr[ord(rschar)]+= 1
                if sarr[ord(rschar)] == tarr[ord(rschar)] and rschar in tset:
                    matches += 1
            if matches == len(tset):
                #print(L,R,matches)
                while L <= R and matches == len(tset):
                    minn = min(minn, R-L+1)
                    if R-L+1 == minn:
                        finalL = L
                        finalR = R+1
                        #output = s[L:R+1]
                        #print(output)
                    lschar = s[L]
                    sarr[ord(lschar)] -= 1
                    if sarr[ord(lschar)] < tarr[ord(lschar)] and lschar in tset:
                        matches -= 1
                    L += 1
                #print("afterwhile",L,R,matches)
                    
        #print(L,R)                
        # if matches == len(t):
        #     minn = min(minn, R-L+1)
        #     if R-L+1 == minn:
        #         output = s[L:R+1]

        return s[finalL:finalR]

        
        
        




        