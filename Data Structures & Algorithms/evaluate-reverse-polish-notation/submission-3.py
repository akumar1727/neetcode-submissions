class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        for i in tokens:
            if i == "+":
                stack.append(int(stack.pop())+int(stack.pop()))
            elif i == "-":
                second = int(stack.pop())
                first = int(stack.pop())
                stack.append(first-second)
            elif i == "*":
                stack.append(int(stack.pop())*int(stack.pop()))
            elif i == "/":
                second = int(stack.pop())
                first = int(stack.pop())
                stack.append(int(first/second))
            else:
                stack.append(i)
        return int(stack.pop())
        