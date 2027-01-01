class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros=0
        for i in nums:
            if i==0:
                zeros+=1
            if zeros>1:
                return [0]*len(nums)
        prod=1
        if zeros==1:
            for i in nums:
                if i!=0:
                    prod*=i
            return [0 if i!=0 else prod for i in nums]
        else:
            for i in nums:
                prod*=i
            return [prod//i for i in nums]