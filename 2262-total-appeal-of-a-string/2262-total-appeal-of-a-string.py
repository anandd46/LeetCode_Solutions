class Solution(object):
    def appealSum(self, s):
        last = {}
        cur = 0
        ans = 0
        for i, c in enumerate(s):
            cur += i - last.get(c, -1)
            last[c] = i
            ans += cur
        return ans