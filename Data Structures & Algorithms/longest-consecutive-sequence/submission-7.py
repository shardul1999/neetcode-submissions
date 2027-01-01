class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0: return 0
        d={}
        maxi=1
        maxi1=0
        for i in nums:
            d[i]=1
        d1 = sorted(d.items(),key=lambda kv:kv[0])
        # print(d1)

        for i in d1:
            if i[0]-1 in d:
                maxi+=1
            else:
                maxi=1
            maxi1=max(maxi1,maxi)
        return maxi1