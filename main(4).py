class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

class Square(Rectangle):
        def __init__(self, length, width):
            super().__init__(length,width)
        
        def area(self):
            return self._Rectangle__length * self._Rectangle__width

class cube(Rectangle):
    def __init__(self, length, width, height):
         super().__init__(length, width)
         self.__height = height

    def volume(self):
        return self._Rectangle__length * self._Rectangle__width * self.__height

class Trapezium(Rectangle):
    def __init__(self, length, width,height):
         super().__init__(length, width)
         self.__height = height
         
    def area(self):
        return 1/2 *(self._Rectangle__length + self._Rectangle__width) * self.__height


trapezium = Trapezium(30,20,15)
square = Square(40,50)

cube = cube(30,20,70)

print(square.area(),"units square")
print(cube.volume(), "cm^3")
print(trapezium.area())




                
        

