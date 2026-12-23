class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        a = []
        for token in tokens:
            if token == "+":
                temp1 = a.pop()
                temp2 = a.pop()
                res = temp1 + temp2
                a.append(res)
            elif token == "*":
                temp1 = a.pop()
                temp2 = a.pop()
                res = temp1 * temp2
                a.append(res)
            elif token == "-":
                temp1 = a.pop()
                temp2 = a.pop()
                res = temp2 - temp1
                a.append(res)
            elif token == "/":
                temp1 = a.pop()
                temp2 = a.pop()
                res = int(temp2/temp1)
                a.append(res)
            else:
                a.append(int(token))
        return a[-1]




