class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums)<=k:
            return nums

        tracker = {}

        for n in nums:
            tracker[n] = tracker.get(n,0) + 1

        sort = dict(sorted(tracker.items(), key=lambda item:item[1]))

        return list(sort.keys())[-k:]