class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort intervals by first element
        # group intervals by overlap
        #   each group has lowest start and highest end
        # return groups
        intervals.sort()
        no_overlap = []
        curr_start = intervals[0][0]
        curr_end = intervals[0][1]
        for i in range(1, len(intervals)):
            s, e = intervals[i][0], intervals[i][1]
            if curr_end < s:
                no_overlap.append([curr_start, curr_end])
                curr_start = s
                curr_end = e
            else:
                curr_end = max(curr_end, e)
        no_overlap.append([curr_start, curr_end])
        return no_overlap