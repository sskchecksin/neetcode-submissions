class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        arr = []
        for i in range(len(position)):
            arr.append([position[i],speed[i]])
        
        arr.sort(reverse=True)
        ans = []

        for i in range(len(arr)):
            if len(ans) == 0:
                ans.append(arr[i])
            else:
                pos,sped = ans[-1]
                t1 = float((target-pos)/sped)
                t2 = float((target-arr[i][0])/arr[i][1])
                
                if t1 < t2:
                    ans.append(arr[i])
        
        return len(ans)