class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n

        # calcula prefix
        prefix = 1
        for i in range(n):
            # aqui armazena apenas
            res[i] = prefix
            prefix *= nums[i]
        
        # calcula o postfix
        postfix = 1
        for i in range(n - 1, -1, -1):
            # agora aqui calcula E armazena
            res[i] *= postfix
            postfix *= nums[i]
        
        return res