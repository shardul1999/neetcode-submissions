class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        s1=''
        s2=''
        for i in range(len(s)):
            if s[i] in s1:
                while s[i] in s1:
                    s1=s1[1:]
                s1+=s[i]
            else:
                s1+=s[i]
            s2=s2 if len(s2)>len(s1) else s1
        return len(s2)