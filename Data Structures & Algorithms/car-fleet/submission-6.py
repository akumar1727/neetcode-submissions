class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        output = 0
        currtimetillend = 0
        posspeedarr = []
        for i in range(len(position)):
            posspeedarr.append((position[i],speed[i]))
        posspeedarr.sort(reverse=True)

        for i in range(len(posspeedarr)):
            #calculate time till end
            position = posspeedarr[i][0]
            speed = posspeedarr[i][1]
            timetotarget = (target-position)/speed
            if timetotarget > currtimetillend:
                output+=1
                currtimetillend = timetotarget
        return output
        