import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(int)
        h = []
        for n in nums:
            res[n] += 1
        for n,c in res.items():
            heapq.heappush(h, (c,n))
        return [i for _,i in heapq.nlargest(k, h)]

