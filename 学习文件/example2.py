import random

class SweetPotato:

    def __init__(self):
        self.time = 0
        print("地瓜已经准备好了")

    def kao(self, time):
        self.time += time
    
    def is_ok(self):
        if self.time < 3:
            print("生的")
        elif self.time < 7:
            print("半身不熟")
        elif self.time < 12:
            print("熟了")
        else:
            print("已烤焦，糊了")


number = {}

a = SweetPotato()            
sui = random.randint(1, 20)
a.kao(sui)
a.is_ok()
