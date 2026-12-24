class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posspeedarr = []
        for i in range(len(position)):
            posspeedarr.append((position[i],speed[i]))
        posspeedarr.sort(reverse=True)
        #print(posspeedarr)
        stack = []
        for i in range(len(posspeedarr)):
            if len(stack)== 0:
                stack.append(posspeedarr[i])
            else:
                pos1 = stack[-1][0]
                sp1 = stack[-1][1]
                pos2 = posspeedarr[i][0]
                sp2 = posspeedarr[i][1]
                if sp2-sp1 == 0:
                    stack.append(posspeedarr[i])
                    continue
                intersection = (pos2-pos1)/(sp1-sp2)
                if intersection < 0 or intersection*sp1+pos1 > target:
                    stack.append(posspeedarr[i])
            #print(stack)
        return(len(stack))


        