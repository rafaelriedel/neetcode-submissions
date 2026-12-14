class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        target = 0
        solutions = []
        nums.sort()
        for i in range(len(nums) - 2):
            # skips i repeated
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left, right = i+1, len(nums) - 1
            while left < right:
                s = nums[i] + nums[left] + nums[right]
                if s < target:
                    left += 1
                elif s > target:
                    right -= 1
                else:
                    solutions.append([nums[i], nums[left], nums[right]])
                    # nums[left] == nums[left+1]: skips the next repeated
                    while left < right and nums[left] == nums[left+1]:
                        left += 1
                    
                    # nums[right] == nums[right-1]: skips the next
                    while left < right and nums[right] == nums[right-1]:
                        right -= 1
                    
                    left += 1
                    right -= 1


        
        return solutions
