class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        pairs = {')':'(', '}': '{', ']':'['}

        if len(s) %2 !=0:
            return False

        for bracket in s:
            # if bracket is closed -> no stack = false, -> doesnt match pair on top of stack -> false
            if bracket in pairs:
                if not stack or stack[-1] != pairs[bracket]:
                    return False
                stack.pop()
            else:
                stack.append(bracket)
        return not stack
    