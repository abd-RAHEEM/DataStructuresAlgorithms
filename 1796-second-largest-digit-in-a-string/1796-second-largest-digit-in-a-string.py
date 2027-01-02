class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        nums=['0','1','2','3','4','5','6','7','8','9']
        num=[]
        for c in s:
            if c in nums:
                if int(c) not in num:
                    num.append(int(c))
        num.sort()
        return num[-2] if len(num)>1 else -1
        