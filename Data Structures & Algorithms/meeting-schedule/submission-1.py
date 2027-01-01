"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda kv:kv.end)
        if len(intervals)==0: return True
        last=intervals[0].end
        count=1
        for i in range(1,len(intervals)):
            if intervals[i].start>=last:
                last=intervals[i].end
                count+=1
        return len(intervals)==count