class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        res = ""
        i,j=0,len(self.store[key]) - 1
        values = self.store[key]
        while i<=j:
            mid = (i + j) //2
            if values[mid][0] <= timestamp:
                res = values[mid][1]
                i = mid + 1
            else: j = mid - 1
        return res

        
