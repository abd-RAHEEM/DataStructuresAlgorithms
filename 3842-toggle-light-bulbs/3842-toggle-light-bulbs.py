class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        status={}
        for light in bulbs:
            if light in status:
                if status[light]==1:
                    status[light]=0
                else:
                    status[light]=1
            else:
                status[light]=1
        cnt=[]
        for light,st in status.items():
            if st==1:
                cnt.append(light)
        cnt.sort() 
        return cnt