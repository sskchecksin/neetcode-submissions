class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0] * len(temperatures)
        a = []
        for i in range(len(temperatures)-1,-1,-1):
            if len(a) == 0:
                a.append(i)
            else:
                while len(a) > 0 and temperatures[i] >= temperatures[a[-1]]:
                    a.pop()
                if len(a) > 0:
                    ans[i] = a[-1] - i
                a.append(i)
        return ans