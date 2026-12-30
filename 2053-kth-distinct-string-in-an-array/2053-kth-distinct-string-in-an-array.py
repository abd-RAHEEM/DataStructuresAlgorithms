class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        from collections import Counter
        c=Counter(arr)
        
        stk=[]
        for s in arr:
            if c[s]==1:
                stk.append(s)
        return "" if len(stk)<k else stk[k-1]

        