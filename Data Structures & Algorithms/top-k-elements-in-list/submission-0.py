class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res_map = defaultdict(int)
        size_map = defaultdict(set)
        max_num = 0
        for n in nums:
            res_map[n] += 1
            curr_num = res_map[n]
            max_num = max(curr_num, max_num)
            size_map[curr_num].add(n)
        res_list = set()
        while len(res_list) < k:
            res_list |= size_map[max_num]
            max_num -= 1
        return list(res_list)
        
            
        
        