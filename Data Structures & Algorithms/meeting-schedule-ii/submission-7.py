"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) in [0,1]:return len(intervals)
        l=0
        r=0
        l1=[]
        r1=[]
        for i in range(len(intervals)):
            l1.append(intervals[i].start)
            r1.append(intervals[i].end)
        l1.sort()
        r1.sort()
        count=0
        best=0
        while l<len(l1):
            if l1[l]<r1[r]:
                l+=1
                count+=1
            else:
                r+=1
                count-=1
            best=max(best,count)
        return best


