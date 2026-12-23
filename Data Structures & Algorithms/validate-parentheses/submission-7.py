class Solution:
    def isValid(self, s: str) -> bool:
        a = []
        for i in s:
            if i == '[' or i == '{' or i == '(':
                a.append(i)
            elif len(a) == 0:
                return False
            elif i == ']':
                if a[-1] != '[':
                    return False
                a.pop()
            elif i == '}':
                if a[-1] != '{':
                    return False
                a.pop()
            else:
                if a[-1] != '(':
                    return False
                a.pop()
            
        if len(a) != 0:
            return False
        return True