class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        best=0
        best1=0
        n=len(s)
        maxi=0
        d={}
        l=0
        for i in range(n):
            if s[i] in d:
                d[s[i]]+=1
            else:
                d[s[i]]=1            
            best1=max(best1,d[s[i]])
            while ((i-l+1)-best1)>k:
                d[s[l]]-=1
                best1=max(best1,d[s[l]])
                l+=1
            best=max(best,i-l+1)
        return best