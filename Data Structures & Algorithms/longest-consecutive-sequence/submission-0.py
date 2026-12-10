class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0
        for i in nums:
            # check for left neighbor
            if i-1 not in nums: # O(1)
                # start of a sequence
                j = i
                sequence = []
                while True:
                    if j not in nums:
                        break
                    sequence.append(j)
                    j += 1
                if len(sequence) > longest:
                    longest = len(sequence)
        
        return longest
                
