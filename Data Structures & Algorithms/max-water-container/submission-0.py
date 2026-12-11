class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        l, r = 0, len(heights)-1
        while l < r:
            h_l, h_r = heights[l], heights[r]
            min_height = min(h_l, h_r)
            length = r-l
            res = max(res, min_height*length)
            if h_l < h_r:
                l += 1
            else:
                r -= 1
        return res
        