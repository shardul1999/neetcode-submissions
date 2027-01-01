class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        dq = deque()
        n=len(temperatures)
        l=[]
        for i in range(n):
            x=1
            while dq and temperatures[dq[-1]]<=temperatures[n-i-1]:
                dq.pop()
            if len(dq)==0:
                x=0
            else:
                x=dq[-1]-(n-i-1)
            dq.append(n-i-1)
            l.append(x)
        return l[::-1]