class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        l1=sorted(nums)
        l2=[]
        for i in range(len(nums)):
            if l1[i]>0:
                break
            if i>0 and l1[i]==l1[i-1]:
                continue
            l=i+1
            r=len(nums)-1
            while l<r:
                if (l1[l]+l1[r])==-l1[i]:
                    l2.append([l1[i],l1[l],l1[r]])
                    l+=1
                    r-=1
                    while l<len(l1) and l1[l]==l1[l-1]:
                        l+=1
                elif (l1[l]+l1[r])>-l1[i]:
                    r-=1
                else:
                    l+=1
        return l2         




