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
        if not items:
            return ""
        for val, ts in reversed(items):
            if ts <= timestamp:
                return val
        return ""