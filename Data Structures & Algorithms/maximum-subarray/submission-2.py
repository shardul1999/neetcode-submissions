class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sum_curr=nums[0]
        sum_max=nums[0]
        for i in range(1,len(nums)):
            if sum_curr>=0:
                sum_curr=sum_curr+nums[i]
            else:
                sum_curr=nums[i]
            sum_max=max(sum_max,sum_curr)
        return sum_max