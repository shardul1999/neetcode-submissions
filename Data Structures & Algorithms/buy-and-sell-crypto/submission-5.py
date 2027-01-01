class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices)==1: return 0
        mini=prices[0]
        l=0
        maxi=prices[1]
        r=1
        p=0
        if mini>maxi:
            mini=maxi
        else:
            p=max(p,maxi-mini)
        # print(maxi,' ',mini)
        for i in range(2,len(prices)):
            maxi=prices[i]
            p=max(p,maxi-mini)
            mini=min(prices[i],mini)
            # print(maxi,' ',mini,' ',p)
        return max(0,p)