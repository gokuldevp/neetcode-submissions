class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        tracker = {}

        for e in s:
            tracker[e] = tracker.get(e,0) + 1

        for e in t:
            tracker[e] = tracker.get(e,0)
            if not tracker[e]:
                return False
            tracker[e] -= 1

        return True

