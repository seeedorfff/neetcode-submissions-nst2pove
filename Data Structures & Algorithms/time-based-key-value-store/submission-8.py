from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.timeStore = defaultdict(list)        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timeStore[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        timeValues = self.timeStore.get(key, [])

        # binary
        l, r = 0, len(timeValues) - 1

        while l <= r:
            m = (l + r) // 2
            if timeValues[m][1] <= timestamp:
                res = timeValues[m][0]
                l = m + 1
            else:
                r = m - 1
        
        return res
        