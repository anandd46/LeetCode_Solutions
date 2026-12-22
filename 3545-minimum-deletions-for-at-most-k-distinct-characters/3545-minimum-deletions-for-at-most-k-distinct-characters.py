from collections import Counter

class Solution(object):
    def minDeletion(self, s, k):
        counts = sorted(Counter(s).values())
        if len(counts) <= k:
            return 0
        return sum(counts[:len(counts) - k])