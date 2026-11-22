
from typing import List

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token == "+":
                b, a = stack.pop(), stack.pop()
                stack.append(a + b)

            elif token == "-":
                b, a = stack.pop(), stack.pop()
                stack.append(a - b)

            elif token == "*":
                b, a = stack.pop(), stack.pop()
                stack.append(a * b)

            elif token == "/":
                b, a = stack.pop(), stack.pop()
                stack.append(int(a / b))

            else:
                stack.append(int(token))

        return stack[0]


# Main program
tokens = ["2", "1", "+", "3", "*"]

obj = Solution()
print("Answer:", obj.evalRPN(tokens))
