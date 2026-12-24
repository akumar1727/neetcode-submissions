class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0]*len(temperatures)
        for i in range(len(temperatures)):
            if len(stack)==0:
                stack.append(i)
            else:
                while len(stack) and temperatures[i] > temperatures[stack[-1]]:
                    index= stack.pop()
                    output[index]=i-index
                stack.append(i)
        return output
        