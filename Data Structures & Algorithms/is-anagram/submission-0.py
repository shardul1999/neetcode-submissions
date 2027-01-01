class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        d1={}
        d2={}
        for i in s:
            if i in d1:
                d1[i]+=1
            else:
                d1[i]=1
        for i in t:
            if i in d2:
                d2[i]+=1
            else:
                d2[i]=1
        for i in s:
            # print(i)
            # print(d1)
            # print(d2)
            if (i in d1 and i not in d2) or (i in d2 and i not in d1) or d1[i]!=d2[i]:
                return False        
        return True