class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles=sorted(piles)

        def check_k(k: int):
            hours=0
            for i in range(len(piles)):
                hours+=math.ceil(piles[i]/k)
            return hours<=h
        l=1
        r=max(piles)
        # for i in range(l,r+1):
        #     if check_k(i):
        #         return i
        while l<r:
            mid=(r+l)//2
            if check_k(mid):
                r=mid
            else:
                l=mid+1
        return l




