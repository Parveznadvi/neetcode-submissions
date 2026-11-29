class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        validBrackets = {")":"(", "}":"{", "]":"["}

        for c in s:
            if c in validBrackets:
                if stack and stack[-1] == validBrackets[c]:
                    stack.pop()
                else:
                    return False            
            else:
                stack.append(c)

        if len(stack)==0:
            return True
        else:
            return False



        