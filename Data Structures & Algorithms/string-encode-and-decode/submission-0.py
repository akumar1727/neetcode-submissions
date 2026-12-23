class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr=""
        for string in strs:
            strlen = len(string)
            encodedStr=encodedStr+str(strlen)+'#'+string
        return encodedStr



    def decode(self, s: str) -> List[str]:
        idx = 0
        finalarr = []
        #   5#Hello5#World
        while idx < len(s):
            numstr = ""
            while s[idx] != '#':
                numstr += s[idx]
                idx+=1
            num = int(numstr)
            finalarr.append(s[idx+1:idx+num+1])
            idx = idx+num+1
        return finalarr



