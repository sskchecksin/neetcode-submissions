class Solution:
    def calPoints(self, operations: List[str]) -> int:
        a = []
        for i in operations:
            if i == "+":
                temp1 = a[-1]
                temp2 = a[-2]
                num = temp1 + temp2
                a.append(num)
            elif i == "C":
                a.pop()
            elif i == "D":
                temp1 = a[-1]
                temp1 *= 2
                a.append(temp1)
            else:
                a.append(int(i))
        
        ans = 0
        
        for i in a:
            ans += i

        return ans           
