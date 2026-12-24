class Solution:
    def isValid(self, s: str) -> bool:

        runningString = []
        for i in s:
            if i == '(' or i =='{' or i =='[':
                runningString.append(i)
            elif i == ')':
                if not runningString or runningString[-1] != '(':
                    return False
                else:
                    runningString.pop()
            elif i == '}':
                if not runningString or runningString[-1] != '{':
                    return False
                else:
                    runningString.pop()
            elif i == ']':
                if not runningString or runningString[-1] != '[':
                    return False
                else:
                    runningString.pop()
        
        return not runningString


        