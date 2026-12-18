class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        i = 0
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            l = i+1
            r = len(nums)-1
            target = - nums[i]
            while l < r:
                s = nums[l] + nums[r]
                if s == target:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[r] == nums[r+1] and r > 1:
                        r -= 1
                    while nums[l] == nums[l-1] and l < len(nums)-1:
                        l += 1
                elif s < target:
                    l += 1
                else:
                    r -= 1
                
            i += 1
        return res