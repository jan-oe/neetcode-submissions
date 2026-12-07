class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res_map = defaultdict(int)
        for n in nums:
            res_map[n] += 1
        freq_map = defaultdict(list)
        for j in res_map.keys():
            freq_map[res_map[j]].append(j)
        largest_freq = max(freq_map.keys())
        res_list = []
        while len(res_list) < k:
            res_list += freq_map[largest_freq]
            print(res_list)
            largest_freq -= 1
        return res_list
        
            
        
        