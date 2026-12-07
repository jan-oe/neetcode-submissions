class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, suffix = [1]*len(nums), [1]*len(nums)
        preprod = 1
        suprod = 1
        n = len(nums)
        for i in range(1, len(nums)):
            preprod *= nums[i-1]
            prefix[i] = preprod
            suprod *= nums[n-i]
            suffix[n-i-1] = suprod
        return [prefix[i]*suffix[i] for i in range(len(nums))]

        