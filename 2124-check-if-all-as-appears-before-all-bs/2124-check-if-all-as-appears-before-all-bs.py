class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """
        if 'a' not in s:
            return True
        if 'ba' in s:
            return False
        return True
        