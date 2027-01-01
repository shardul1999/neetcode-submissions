class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        d1={}
        d2={}
        for i in range(len(s)):
            if s[i] in d1:
                d1[s[i]]+=1
            else:
                d1[s[i]]=1
            if t[i] in d2:
                d2[t[i]]+=1
            else:
                d2[t[i]]=1
        if len(d1.keys())!=len(d2.keys()):
            return False
        for i in d1.keys():
            if i not in d2 or d1[i]!=d2[i]:
                return False
        return True