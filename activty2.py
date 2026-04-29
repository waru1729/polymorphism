from abc import ABC,abstractmethod
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
        print("i can walk and run")
class snake(animal):
    def move(self):
        print("i can crawl")
class dog(animal):
    def move(self):
        print("i bark")
class lion(animal):
    def move(self):
        print("i can roar")
R=human()
R.move()
R=snake()
R.move()
R=dog()
R.move()
R=lion()
R.move()
