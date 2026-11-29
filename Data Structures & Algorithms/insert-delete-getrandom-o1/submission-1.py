import random

class RandomizedSet:

    def __init__(self):
        self.values = []
        self.value_map = {} # value : index

    def insert(self, val: int) -> bool:
        res = val not in self.value_map

        if res:
            value_index = len(self.values)
            self.value_map[val] = value_index
            self.values.append(val)
        
        return res

    def remove(self, val: int) -> bool:
        res = val in self.value_map
        if res:
            # get idx
            rm_val_idx = self.value_map[val]
            last_val = self.values[-1]
            
            # swap w/ last in list
            self.values[rm_val_idx] = last_val
            self.value_map[last_val] = rm_val_idx

            # delete from list & map
            self.values.pop()
            del self.value_map[val]
        
        return res

    def getRandom(self) -> int:
        return random.choice(self.values)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()