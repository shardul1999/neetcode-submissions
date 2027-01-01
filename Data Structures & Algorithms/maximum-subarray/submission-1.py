class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        s1=nums[0]
        maxi=nums[0]
        for i in range(1,len(nums)):
            s1=max(nums[i],s1+nums[i])
            maxi=max(maxi,s1)
        return maxi