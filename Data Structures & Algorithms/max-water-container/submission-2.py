class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # buckets = {}

        # leading, ending = 0,0

        # for i in range(heights):
        #     for j in range(1,heights):
        #         if(buckets[leading] - heights[j] > buckets[leading] - buckets[ending]):
        #             leading = max(leading, nums[i])
        #             ending = max(ending, nums[j])

        #             buckets[leading] = i
        #             buckets[ending] = j
        
        
        res = 0

        l, r = 0, len(heights) - 1

        while l < r:
            area = (r-l) * min(heights[l], heights[r])
            res = max(res, area)

            if heights[l] < heights[r]:
                l+=1
            
            else:
                r-=1

        return res