class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0
        for i in nums:
            # check for left neighbor
            if i-1 not in nums: # O(1)
                # start of a sequence
                j = i
                sequence_len = 0
                while True:
                    if j not in nums:
                        break
                    sequence_len += 1
                    j += 1
                if sequence_len > longest:
                    longest = sequence_len
        
        return longest
                
