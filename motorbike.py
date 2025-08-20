class Motorbike:
    def __init__(self,clr,ltr):
        self.wheels = 2
        self.colour = clr
        self.handlebar = 1
        self.engine = ltr

Motorbike1 = Motorbike("blue",3)
print(Motorbike1.engine)
print(Motorbike1.colour)