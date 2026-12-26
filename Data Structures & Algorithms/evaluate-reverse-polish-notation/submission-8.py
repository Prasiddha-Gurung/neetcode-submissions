class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        for i in tokens:
            if i == '+':
                a = stack.pop()
                b = stack.pop()
                c = int(b) + int(a)
                stack.append(str(c))
            elif i == '-':
                a = stack.pop()
                b = stack.pop()
                c = int(b) - int(a)
                stack.append(str(c))
            elif i == '*':
                a = stack.pop()
                b = stack.pop()
                c = int(b) * int(a)
                stack.append(str(c))
            elif i == '/':
                a = stack.pop()
                b = stack.pop()
                c = int(int(b) / int(a))
                stack.append(str(c))
            else:
                stack.append(i)
            
        
        return int(stack[0])
        