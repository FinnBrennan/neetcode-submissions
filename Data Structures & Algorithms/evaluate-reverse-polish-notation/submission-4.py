class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        

        stack = []
        ops = ["+", "-", "*", "/"]

        for token in tokens:
            if token in ops:
                b = int(stack.pop())
                a = int(stack.pop())

                # new_a = a operation b
                if token == ops[0]:
                    new_a = a + b
                elif token == ops[1]:
                    new_a = a - b
                elif token == ops[2]:
                    new_a = a * b
                elif token == ops[3]:
                    new_a = a / b

                stack.append(new_a)

            else:
                stack.append(token)

        return int(stack[0])