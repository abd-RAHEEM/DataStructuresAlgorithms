# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int
        :rtype: int
        """
        low=1
        high=n
        m=float('inf')
        if n==1 and isBadVersion(1):
            return n
        while low<high:
            mid=(low+high)//2 
            if isBadVersion(mid):
                m=min(m,mid)
                high=mid
                continue
            else:
                low=mid+1
        return low

        