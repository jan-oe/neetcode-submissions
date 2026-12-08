class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_list = [1]*len(nums)
        suffix_list = [1]*len(nums)

        acc = 1
        for i in range(1, len(nums)):
            acc *= nums[i-1]
            prefix_list[i] = acc
        acc = 1
        for j in range(len(nums)-2, -1, -1):
            acc *= nums[j+1]
            suffix_list[j] = acc
        
        return [prefix_list[i]*suffix_list[i] for i in range(len(nums))]