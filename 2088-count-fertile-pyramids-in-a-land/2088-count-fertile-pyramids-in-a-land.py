class Solution(object):
    def countPyramids(self, grid):
        m, n = len(grid), len(grid[0])

        def count(rows):
            dp = [0] * n
            total = 0
            for r in rows:
                new_dp = [0] * n
                row = grid[r]
                for c in range(n):
                    if row[c]:
                        if 0 < c < n - 1:
                            h = 1 + min(dp[c - 1], dp[c], dp[c + 1])
                        else:
                            h = 1
                        new_dp[c] = h
                        total += h - 1
                dp = new_dp
            return total

        return count(range(m - 1, -1, -1)) + count(range(m))