class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        if len(intervals) == 1:
            return intervals
        sorted_intervals = sorted(intervals)
        res = [sorted_intervals[0]]
        next = 1

        while next < len(sorted_intervals):
            first = res[-1]
            second = sorted_intervals[next]

            if second[0] < first[1] or second[0] == first[1]:
                f = min(first[0], second[0])
                s = max(first[1], second[1])
                new = [f, s]
                res.pop()
                res.append(new)
            else:
                res.append(second)
            next += 1

        return res
                
            

        