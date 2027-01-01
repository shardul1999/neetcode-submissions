class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d={}
        best=0
        l=0
        n=len(s)
        for i in range(n):
            if s[i] in d:
                d[s[i]]+=1
            else:
                d[s[i]]=1
            while (i-l+1)-max(d.values())>k:
                d[s[l]]-=1
                l+=1
            best=max(best,i-l+1)
        return best
