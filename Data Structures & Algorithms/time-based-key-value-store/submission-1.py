class TimeMap:

    def __init__(self):
        self.dic = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.dic:
            self.dic[key]=[(timestamp,value)]
        else:
            self.dic[key].append((timestamp,value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key in self.dic:

            searchlist = self.dic[key]
        else:
            return ""
        if len(searchlist) == 0:
            return ""
        L = 0
        R = len(searchlist)-1
        #mints = 2**31-1
        while L<=R:
            mid = (L+R)//2
            if searchlist[mid][0] == timestamp:
                return searchlist[mid][1]
            if searchlist[mid][0] > timestamp:
                R = mid-1
            else:
                L = mid +1
        if searchlist[R][0] < timestamp:
            return searchlist[R][1]
        else:
            return ""
            
            
        
