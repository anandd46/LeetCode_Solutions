class Solution(object):
    def maxProduct(self, nums):
        a = b = 0
        for x in nums:
            v = abs(x)
            if v >= a:
                b = a
                a = v
            elif v > b:
                b = v
        return a * b * 100000