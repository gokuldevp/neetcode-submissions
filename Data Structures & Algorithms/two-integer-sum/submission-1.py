class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for k,v in enumerate(nums):
            find = target-v
            if find in seen:
                return [seen[find],k]
            seen[v] = k