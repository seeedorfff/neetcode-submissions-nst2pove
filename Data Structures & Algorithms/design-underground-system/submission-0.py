class UndergroundSystem:
    def __init__(self):
        self.checkInMap = {} # id : (stationName, time)
        self.totalMap = {} # (startstation, endstation) : [totalTime, count]

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.checkInMap[id] = (stationName, t)

    def checkOut(self, id: int, endStation: str, t: int) -> None:
        startStation, startTime = self.checkInMap[id]
        route = (startStation, endStation)
        if route not in self.totalMap:
            self.totalMap[(route)] = [0, 0] 
        
        self.totalMap[route][0] += t - startTime
        self.totalMap[route][1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        totalTime, count = self.totalMap[(startStation, endStation)]
        return total / count        
