class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        seen = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen:
                res += [seen[diff], i]
            seen[n] = i
        return res