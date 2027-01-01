class Solution:
    def merging(self, intervals: List[int])->List[int]:
        intervals.sort(key=lambda kv:kv[0])
        l=[]
        x=intervals[0][0]
        y=intervals[0][1]
        for i in range(1,len(intervals)):
            if intervals[i][0]<=y:
                y=max(y,intervals[i][1])
            else:
                l.append([x,y])
                x=intervals[i][0]
                y=intervals[i][1]
        l.append([x,y])
        return l         
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if len(intervals)==0:return [newInterval]
        l=[]
        l=intervals+[newInterval]
        return self.merging(l)