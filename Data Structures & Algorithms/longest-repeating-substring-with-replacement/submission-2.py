class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxx = 0
        maxletter = s[0]
        L = 0
        freqdict = {}
        output = 0
        for R in range(len(s)):
            if s[R] not in freqdict:
                freqdict[s[R]] = 1
            else:
                freqdict[s[R]]+=1
            maxx = max(maxx,freqdict[s[R]])
            if maxx == freqdict[s[R]]:
                maxletter = s[R]
            if (R-L+1) - maxx > k:
                if s[L]==maxletter:
                    maxx -= 1
                freqdict[s[L]]-= 1
                L+=1
            output = max(output,R-L+1)
        return output

                



        