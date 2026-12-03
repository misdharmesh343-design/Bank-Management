
#POLYMORPHISM -- Method Overriding 
class A:
    def show(self):
        print("This is Parent class A") 
class B(A):
    def show(self):
        print("This is Child Class B")

obj = B()
obj.show() 


class Student:
    def __init__(self):
        self.name = "Tanishq"  #Public Attribute
        self._age = 24 #Protected Attribute
        self.__marks = 70 #Private Attribute (kabhi bhi class ke baahar
        #direct access nahi ho sakta hai)

    def get_marks(self):            #Getter Method
        print(self.__marks)

    def set_marks(self, marks):     #Setter Method
        self.__marks = marks

    def __secret(self):             #Private Method
        self.__secret()


obj = Student() 
print(obj.name)
print(obj._age) 
print(obj.__marks)
obj.get_marks()       
obj.show()    


