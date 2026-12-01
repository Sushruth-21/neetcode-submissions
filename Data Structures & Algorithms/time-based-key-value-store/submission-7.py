class TimeMap:

    def __init__(self):
        self.stack = {}        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.stack:
            self.stack[key] = []
        if not value and self.stack[key]:
            value = self.stack[key][-1]
        self.stack[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        items = self.stack.get(key, [])
        l,r  = 0, len(items) - 1
        res = ""
        
        while l <= r:
            m = (l+r)//2
            val, ts = items[m]
            if ts == timestamp:
                return val
            elif ts < timestamp:
                res =  val
                l = m + 1
            else:
                r = m - 1 
        return res