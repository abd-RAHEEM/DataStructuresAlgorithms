class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n<10:
            return False
        i=10
        turn=0
        while n>=i and i>0:
            n-=i
            i-=1
            turn+=1
        return turn %2==1