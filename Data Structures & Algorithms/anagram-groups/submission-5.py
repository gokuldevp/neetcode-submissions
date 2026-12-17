class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        tracker = {}

        for s in strs:
            sort_s = "".join(sorted(s))
            if sort_s in tracker:
                tracker[sort_s].append(s)
            else:
                tracker[sort_s] = [s]

        return list(tracker.values())