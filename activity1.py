from abc import ABC, abstractmethod
class absClass(ABC):
    def print(self,x):
        print("passed value",x)
    @abstractmethod
    def task(self):
        print("we are in an absclass task")
class testclass(absClass):
    def task(self):
        print("we are inside a test class task")
testobj=testclass()
testobj.task()
testobj.print(100)