class UndergroundSystem:
    def __init__(self):
        self.checkInMap = {} # id : (station, t)
        self.totalMap = {} # (start, end) : [total, count]

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.checkInMap[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start, startTime = self.checkInMap[id]
        route = (start, stationName)
        if route not in self.totalMap:
            self.totalMap[route] = [0, 0]
        self.totalMap[route][0] += (t - startTime)
        self.totalMap[route][1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, count = self.totalMap[(startStation, endStation)]
        return total / count
