class Solution(object):
    def carPooling(self, trips, capacity):
        """
        :type trips: List[List[int]]
        :type capacity: int
        :rtype: bool
        """
        space=[0]*(1001)
        for passenger, fro, to in trips:
            space[fro]+=passenger
            space[to]-=passenger
        current_units=0
        for change in space:
            current_units+=change
            if current_units>capacity:
                return False
        return True