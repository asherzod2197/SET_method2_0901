# REMOVE
class MySet:
    def __init__(self):
        self.data = []

    def remove(self, value):
        if value not in self.data:
            raise KeyError("Bunday element yo‘q")

        new_data = []
        for item in self.data:
            if item != value:
                new_data.append(item)

        self.data = new_data

    def show(self):
        print(self.data)

s = MySet()
s.data = [1, 2, 3, 4]

s.remove(3)
s.show()    

s.remove(10) 
