class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        from collections import Counter
        counts=Counter(s)
        c=sorted(counts.values())
        d=len(counts)
        de=d-k
        if de<=0:
            return 0
        su=sum(c[:de])
        return su
