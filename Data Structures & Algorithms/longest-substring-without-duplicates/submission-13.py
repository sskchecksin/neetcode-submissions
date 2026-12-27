class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        arr = {}
        ans_len = 0
        count = 0
        last = 0
        for a in s:
            if a in arr:
                ans_len = max(ans_len,count - last)
                last = max(last,arr[a] + 1)
            arr[a] = count
            count += 1
        ans_len = max(ans_len,count - last)
        return ans_len