class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tracker = {}

        for e in s:
            tracker[e] = tracker.get(e,0) + 1

        for e in t:
            if tracker.get(e,0)<1:
                return False
            tracker[e] -= 1

        for k,v in tracker.items():
            if v:
                return False
        return True

