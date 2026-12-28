class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        new_intervals = []
        i = 0

        # copy starting intervals
        while i < len(intervals) and intervals[i][0] <= newInterval[0]:
            new_intervals.append(intervals[i])
            i += 1

        # insert new interval
        if new_intervals and newInterval[0] <= new_intervals[-1][1]:
            # merge if overlaps
            new_intervals[-1][1] = max(new_intervals[-1][1], newInterval[1])
        else:
            new_intervals.append(newInterval)

        # copy remaining intervals
        while i < len(intervals):
            if intervals[i][0] <= new_intervals[-1][1]:
                new_intervals[-1][1] = max(new_intervals[-1][1], intervals[i][1])
            else:
                new_intervals.append(intervals[i])
            i += 1

        return new_intervals
