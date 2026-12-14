class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """

        def shift(c,x):
            return chr(ord(c)+int(x))
        chars=list(s)
        for i in range(1,len(chars),2):
            chars[i]=shift(chars[i-1],chars[i])
        return "".join(chars)