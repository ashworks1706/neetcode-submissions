class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # res = []
        # for index, num in enumerate(nums):
        #     mult = 1
        #     for j in nums[:index] + nums[index+1:]:
        #         mult *= j
        #     res.append(mult)
        # return res

        n = len(nums)
        res = [1] * n

        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        
        suffix = 1
        for i in range(n-1,-1,-1): # start stop step
            res[i] *= suffix
            suffix *= nums[i]

        return res
