class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        pairs = {')':'(', '}': '{', ']':'['}

        if len(s) %2 !=0:
            return False

        for bracket in s:
            print(stack)
            # if bracket is closed -> no stack = false, -> doesnt match pair on top of stack -> false
            if bracket in pairs:
                if not stack:
                    return False
                
                elif stack[-1] != pairs[bracket]:
                    return False 
                else: 
                    stack.pop()
            else:
                stack.append(bracket)
        return not stack
    