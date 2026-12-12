class Solution(object):
    def canMakeSubsequence(self, s, t):
        m, n = len(s), len(t)
        if m > n:
            return False

        prefix = [n + 1] * (m + 1)
        prefix[0] = 0
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j < n:
                j += 1
                prefix[i + 1] = j
            else:
                break

        if prefix[m] <= n:
            return True

        j = n
        for i in range(m - 1, -1, -1):
            if prefix[i] < j:
                return True
            j -= 1
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break

        return False