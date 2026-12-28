class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # sort by ending
        intervals.sort(key=lambda i: i[1])
        sorted_intervals = intervals
        n_removed = 0
        kept = sorted_intervals[0]
        for i in range(1, len(sorted_intervals)):
            if self.intervalsOverlap(kept, sorted_intervals[i]):
                # remove current
                n_removed += 1
            else:
                # move to current
                kept = sorted_intervals[i]
        return n_removed

    def intervalsOverlap(self, i: List[int], j: List[int]) -> bool:
        # intervals can touch
        return i[0] < j[1] and j[0] < i[1]
