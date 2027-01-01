class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros=0
        for i in nums:
            if i==0:
                zeros+=1
        if zeros>1:
            return [0 for i in nums]
        elif zeros==1:
            x=1
            for i in nums:
                if i!=0:
                    x*=i
            return [0 if i!=0 else x for i in nums]
        else:
            x=1
            for i in nums:
                x*=i
            return [x//i for i in nums]