class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        n=len(s)
        for i in range(n):
            l=n-i-1
            if l>=0:
                if s[i]==s[n-i-1]:
                    return min(i,n-i-1)
        return -1
        