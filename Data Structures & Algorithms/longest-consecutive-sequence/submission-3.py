class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequences = {}
        for num in nums:
            if num in sequences.keys():
                continue
            left = num-1
            right = num+1
            left_found = left in sequences
            right_found = right in sequences
            left_end, right_end = num, num
            if left_found:
                found_sequence = sequences[left]
                left_end = found_sequence[0]
            if right_found:
                found_sequence = sequences[right]
                right_end = found_sequence[1]
            sequences[left_end] = (left_end, right_end)
            sequences[right_end] = (left_end, right_end)
            sequences[num] = (left_end, right_end)
        longest_sequence = 0
        for s in sequences.values():
            longest_sequence = max(longest_sequence, s[1]-s[0]+1)
        return longest_sequence
