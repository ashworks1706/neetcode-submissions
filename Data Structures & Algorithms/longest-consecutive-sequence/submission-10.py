class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
            
        nums = sorted(set(nums))
        bucket = [[nums[0]]]
        
        for i in range(1, len(nums)):
            if nums[i] - 1 == bucket[-1][-1]:
                bucket[-1].append(nums[i])
            else:
                bucket.append([nums[i]])
                
        return max(len(sub) for sub in bucket)
