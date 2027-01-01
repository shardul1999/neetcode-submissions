class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        d=sorted(d.items(),key = lambda kv:kv[1],reverse=True)
        d=d[:k]
        # print(d)
        return [i[0] for i in d]