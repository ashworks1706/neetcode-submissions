from collections import defaultdict

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = defaultdict(list)
        
        # [ {num: index}, {num:index}]

        for i in range(len(numbers)):
            diff = target - numbers[i]

            if diff in seen and seen[diff] < i:
                # []
                return sorted([seen[diff] + 1, i + 1])

            seen[numbers[i]] = i


        return []
        
            