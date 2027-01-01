"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals)==0:return True
        l=sorted(intervals,key=lambda kv:kv.start)
        y=l[0].end
        for i in range(1,len(l)):
            if l[i].start<y:
                return False
            else:
                y=max(y,l[i].end)
        return True