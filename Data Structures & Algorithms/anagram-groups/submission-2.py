class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_set = defaultdict(list)
        for s in strs:
            key = [0]*26
            for i in s:
                idx = ord(i) - ord('a')
                key[idx] += 1
            key = tuple(key)
            hash_set[key] += [s]
        return list(hash_set.values())