class Solution:
    def trap(self, height: List[int]) -> int:
        maxi=float('-inf')
        l=[]
        r=[]
        for i in height:
            if i>maxi:
                l.append(0)
                maxi=i
            else:
                l.append(maxi)
        maxi=float('-inf')
        for i in height[::-1]:
            if i>maxi:
                r.append(0)
                maxi=i
            else:
                r.append(maxi)
        r=r[::-1]
        water=0
        # print(l)
        # print(r)
        for i in range(len(height)):
            water+=max(min(l[i],r[i])-height[i],0)
        return water



        