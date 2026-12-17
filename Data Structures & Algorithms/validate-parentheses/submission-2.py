class Solution:
    def isValid(self, s: str) -> bool:
        parenthesis = {')':'(', ']':'[', '}' : '{'}
        stack = []
        for c in s:
            if c == '(' or c == '{' or c == '[':
                stack.append(c)
            else:  
                if stack:
                    if stack.pop() == parenthesis.get(c):
                        continue
                    else:
                        return False
                else:
                    return False
        return len(stack) == 0
