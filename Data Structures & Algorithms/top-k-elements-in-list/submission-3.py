class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hs = defaultdict(int)
        for n in nums: 
            hs[n] += 1
        tpls = []
        for key, val in hs.items():
            tpls.append((key, val))
        tpls.sort(key = lambda tup: tup[1])
        res = []
        idx = len(tpls)-1
        for i in range(k):
            res.append(tpls[idx][0])
            idx -= 1
        return res

