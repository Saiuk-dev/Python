class shape:
    def __init__(self,color,is_filled):
        self.color = color
        self.is_filled = is_filled

class circle(shape):
    def __init__(self,color,is_filled,radius):
        super().__init__(color,is_filled)
        self.radius = radius

class square(shape):
    def __init__(self,color,is_filled,width):
        self.width = width
        super().__init__(color,is_filled)


class triange(shape):
    def __init__(self,color,is_filled,width,height):
        self.width = width
        self.height = height
        super().__init__(color,is_filled)

Circle = circle(color="Red",is_filled=True,radius=5)
print(Circle.color)
print(Circle.is_filled)
print(Circle.radius)

