class Solution(object):
    def findTheDistanceValue(self, arr1, arr2, d):
        """
        :type arr1: List[int]
        :type arr2: List[int]
        :type d: int
        :rtype: int
        """
        cnt=0

        for num in arr1:
            t=True
            for num2 in arr2:
                if abs(num-num2)<=d:
                    t=False
            if t==True:
                cnt+=1
        return cnt
        