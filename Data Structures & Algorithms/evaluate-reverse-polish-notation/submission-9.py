class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ls = []
        for t in tokens:
            if t not in "+-/*":
                ls.append(int(t))
            else:
                b = ls.pop()
                a = ls.pop()
                if t == "+":
                    ls.append(a+b)
                elif t == "-":
                    ls.append(a-b)
                elif t == "*":
                    ls.append(a*b)
                elif t == "/":
                    ls.append(int(a/b))
        return ls[0]

