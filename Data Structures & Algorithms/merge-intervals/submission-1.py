class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # [[1,3], [2,6]]
        intervals.sort(key = lambda i : i[0])
        output = [intervals[0]]       # output = [1,3]

        for start, end in intervals:  
            lastEnd = output[-1][1]   # lastEnd = 3

            if start <= lastEnd:                # if 2 <= 3
                output[-1][1] = max(lastEnd, end)  # [1,x] -> x = max(3,6)
            else:
                output.append([start, end])
        return output
        