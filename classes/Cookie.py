class Cookie:
    def __init__(self,color):
        self.color = color
    
    def get_color(self):
        return self.color
    
    def set_color(self,color):
        self.color = color


Cookie_one = Cookie('green')
Cookie_two = Cookie('blue')

print("Color of the first one is:",Cookie_one.get_color())
print("Color of the second one is:",Cookie_two.get_color())