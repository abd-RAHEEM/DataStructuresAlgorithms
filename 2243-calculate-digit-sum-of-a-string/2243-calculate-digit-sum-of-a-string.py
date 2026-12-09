class Solution(object):
    def digitSum(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        while len(s)>k:
            st=[]
            for i in range(0,len(s),k):
                group_sum=sum(int(num) for num in s[i:i+k])
                st.append(str(group_sum))
            s="".join(st)
        return s

            

        