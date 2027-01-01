class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums1=sorted(nums)
        n=len(nums)
        l1=[]
        for i in range(n):
            l=i+1
            r=n-1
            while l<r:
                if nums1[l]+nums1[r]==-nums1[i]:
                    input=[nums1[i],nums1[l],nums1[r]]
                    if input not in l1:
                        l1.append(input)
                    l+=1
                    r-=1
                elif (nums1[l]+nums1[r])>-nums1[i]:
                    r-=1
                else:
                    l+=1
            # print(l1)
        return l1
            