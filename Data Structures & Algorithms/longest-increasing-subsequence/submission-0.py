class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        d={}
        for i in range(len(nums)):
            maxi=0
            for j in list(d.keys()):
                if j<nums[i]:
                    maxi=max(maxi,d[j])
            d[nums[i]]=maxi+1
        return max(list(d.values()))