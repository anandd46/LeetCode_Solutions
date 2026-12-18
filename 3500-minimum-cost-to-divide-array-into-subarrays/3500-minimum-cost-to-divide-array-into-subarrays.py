class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        total_cost = C[n]
        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            ci = C[i]
            add = k * (total_cost - ci)
            best = float('inf')
            for j in range(i + 1, n + 1):
                val = P[j] * (C[j] - ci) + dp[j]
                if val < best:
                    best = val
            dp[i] = best + add

        return dp[0]