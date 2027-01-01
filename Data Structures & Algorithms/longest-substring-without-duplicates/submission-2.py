class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        s1=''
        maxi=0
        for i in range(len(s)):
            if s[i] in s1:
                while s[i] in s1:
                    s1=s1[1:]
                s1+=s[i]
            else:
                s1+=s[i]
            maxi=max(maxi,len(s1))
        return maxi