"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # intervals.sort(key=lambda kv:kv.start)
        if len(intervals)==0 or len(intervals)==1: return len(intervals)
        count=1
        l=1
        r=0
        l1=[i.start for i in intervals]
        l1.sort()
        r1=[i.end for i in intervals]
        r1.sort()
        n=len(intervals)
        maxi=0
        for i in range(1,len(intervals)):
            # print(l1[l],' and ',r1[r])
            if l1[l]<r1[r]:
                count+=1
                l+=1
            else:
                count-=1
                r+=1
            maxi=max(maxi,count)
        return maxi






