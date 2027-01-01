class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l1=r1=0
        l=0
        d={}
        mini=float('inf')
        for i in t:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for i in range(len(s)):
            if s[i] in d:
                d[s[i]]-=1
            while max(d.values())<=0:
                if mini>(i-l+1):
                    mini=i-l+1
                    l1=l
                    r1=i+1
                if s[l] in d:
                    d[s[l]]+=1
                l+=1
        return s[l1:r1] if mini!=float('inf') else ''
            